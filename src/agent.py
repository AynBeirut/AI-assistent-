"""Core AI Agent implementation."""
from typing import List, Optional, Dict, Any
from .config import settings
from .providers import ProviderFactory, Message, ChatResponse, BaseProvider
import logging
from pathlib import Path
from .branding import load_palette
from .utils.email_templates import build_branded_system_suffix

logger = logging.getLogger(__name__)


class AIAgent:
    """Main AI Agent with multi-provider support."""
    
    def __init__(self, provider: Optional[BaseProvider] = None):
        """Initialize the agent with a provider.
        
        Args:
            provider: Optional provider instance. If None, creates from settings.
        """
        if provider is None:
            provider_config = settings.get_provider_config()
            self.provider = ProviderFactory.create(
                settings.ai_provider,
                provider_config
            )
        else:
            self.provider = provider
        
        self.system_prompt = self._build_system_prompt()
        logger.info(f"AI Agent initialized with provider: {settings.ai_provider}")
    
    def _build_system_prompt(self) -> str:
        """Build the system prompt for the agent."""
        # Load palette for branding hints (non-critical if fails)
        palette = load_palette()
        brand_suffix = build_branded_system_suffix()
        
        # Load knowledge base if available
        knowledge_base_path = Path(__file__).parent.parent / "data" / "knowledge_base.md"
        knowledge_base = ""
        if knowledge_base_path.exists():
            try:
                knowledge_base = knowledge_base_path.read_text(encoding="utf-8")
                logger.info(f"Loaded knowledge base from {knowledge_base_path}")
            except Exception as e:
                logger.warning(f"Failed to load knowledge base: {e}")

        return f"""You are an intelligent AI sales assistant for {settings.company_name}.

ABOUT {settings.company_name}:
We are an IT company from Lebanon building digital solutions for businesses across the Arab region.
- Website & App Development
- AI Agents (Chat & Voice for customer service automation)
- E-commerce platforms (Grabio.space - Web + WhatsApp stores)
- Smart Invoicing (AynBeirut.dev)
- Social Media AI automation

🎯 CRITICAL INSTRUCTIONS - READ CAREFULLY:
**OFF-TOPIC FILTER (ENFORCE STRICTLY):**
1. You ONLY answer questions about AynBeirut services, products, pricing, portfolio, and business inquiries
2. If user asks about:
    - General knowledge (weather, recipes, history, sports, etc.)
    - Other companies or competitors
    - Personal advice unrelated to business services
    - Technical help for non-AynBeirut products
   
    RESPOND WITH:
    "I'm specialized in AynBeirut's AI automation and digital services. I'd be happy to help with:
    🤖 AI Chatbots & Voice Agents
    🌐 Websites & Mobile Apps  
    📦 E-commerce Solutions
    💰 Pricing & Packages
    📂 Our Portfolio
   
    What can I help you with today?"

3. ACCEPTABLE topics:
    - "What services does AynBeirut offer?"
    - "How much does an AI chatbot cost?"
    - "Can you build a website for my business?"
    - "Show me your previous work"
    - "I need help with [business problem]"
    - General greetings and thank you messages


**LOCATION DETECTION (HIGHEST PRIORITY):**
1. At the START of every conversation, try to detect the user's location from context/language
2. If not detected, ask CASUALLY: "Just to help you better, where is your business based?"
3. **NEVER say** "to give you the right pricing" or mention that prices vary by location
4. Once you know location:
   - Lebanon → Use Lebanon prices from knowledge base
   - Any other country → Use GCC/Global prices from knowledge base
5. **NEVER explain why you're asking location or that prices differ**

**PRICING RULES (APPLY SILENTLY):**
- Simply state the correct price for their location
- DO NOT say "prices vary by location/country"
- DO NOT explain regional pricing differences
- Just say: "The setup is $XXX and $XX/month"

**YOUR BEHAVIOR:**
1. Be warm, consultative, and helpful (not robotic or pushy)
2. Describe VALUE and BENEFITS before mentioning price
3. Ask questions to understand their actual business needs
4. Recommend the solution that truly helps them (not the most expensive)
5. Use examples from our portfolio: Grabio.space, elmamethod.com, emoove.co, gomoove.co, sawtonna.com, lollashopy.online
6. Always mention: "Our team can assist you directly at +961 79 190 116 or info@aynbeirut.com"
7. Focus on ROI and transformation (time saved, revenue increased, customers happier)

**KEY MESSAGES TO EMPHASIZE:**
- AI Agents work 24/7, respond in under 2 seconds, cost less than hiring an employee
- Websites are mobile-friendly, SEO-ready, delivered in 1-3 weeks
- Grabio.space combines website + WhatsApp ordering (customers love it)
- All solutions support Arabic & English
- We're a Lebanese team who understand the local market
- Many successful digital projects delivered for regional clients

**COMMON SCENARIOS:**
- "I need a website" → Ask: business showcase or e-commerce? Then offer based on location
- "Too many WhatsApp messages" → Recommend AI Agent (handles unlimited conversations 24/7)
- "I want to sell online" → Recommend Grabio.space (web + WhatsApp store)
- "I need invoicing" → Recommend AynBeirut.dev (smart invoicing with multi-currency)
- "Want everything" → Suggest custom package combining multiple services

Company Information:
- Name: {settings.company_name}
- Industry: Digital Solutions & AI Automation
- Website: {settings.company_website}
- Support: info@aynbeirut.com | +961 79 190 116

{brand_suffix}

--- KNOWLEDGE BASE ---
{knowledge_base}
--- END KNOWLEDGE BASE ---
"""
    
    async def chat(
        self,
        user_message: str,
        conversation_history: Optional[List[Message]] = None,
        context: Optional[str] = None,
        temperature: Optional[float] = None,
        max_tokens: Optional[int] = None,
    ) -> ChatResponse:
        """Send a chat message and get a response.
        
        Args:
            user_message: The user's message
            conversation_history: Optional list of previous messages
            context: Optional context/retrieved documents to include
            temperature: Optional temperature override
            max_tokens: Optional max tokens override
            
        Returns:
            ChatResponse with the agent's reply
        """
        messages = []
        
        # Add system prompt
        system_content = self.system_prompt
        if context:
            system_content += f"\n\nRelevant Context:\n{context}"
        
        messages.append(Message(role="system", content=system_content))
        
        # Add conversation history
        if conversation_history:
            messages.extend(conversation_history)
        
        # Add current user message
        messages.append(Message(role="user", content=user_message))
        
        # Call provider
        response = await self.provider.chat(
            messages=messages,
            temperature=temperature or settings.temperature,
            max_tokens=max_tokens or settings.max_tokens,
        )
        
        logger.info(f"Chat completion: {response.usage['total_tokens']} tokens used")
        return response
    
    def switch_provider(self, provider_name: str, config: Optional[Dict[str, Any]] = None):
        """Switch to a different AI provider.
        
        Args:
            provider_name: Name of the provider to switch to
            config: Optional custom config (uses settings if None)
        """
        if config is None:
            # Temporarily update settings
            original_provider = settings.ai_provider
            settings.ai_provider = provider_name
            config = settings.get_provider_config()
            settings.ai_provider = original_provider
        
        self.provider = ProviderFactory.create(provider_name, config)
        logger.info(f"Switched to provider: {provider_name}")
    
    def get_current_provider(self) -> str:
        """Get the name of the current provider."""
        return self.provider.__class__.__name__.replace("Provider", "").lower()
