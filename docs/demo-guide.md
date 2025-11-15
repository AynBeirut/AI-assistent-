# Client Demo Script for AynBeirut AI Agent

Quick guide for demonstrating the AI agent to clients and closing sales.

## Pre-Demo Setup (5 minutes)

1. **Install and configure**:
   ```powershell
   .\install.ps1
   # Edit .env and add your OpenAI API key
   ```

2. **Start the server**:
   ```powershell
   npm run dev
   ```

3. **Verify it's running**:
   - Open browser: `http://localhost:8000/docs`
   - You should see the Swagger UI

## Demo Flow (10-15 minutes)

### Part 1: Introduction (2 minutes)

**What to say**:
> "This is AynBeirut's custom AI assistant. It can handle customer inquiries 24/7, recommend products, generate quotes, and provide instant support. It's powered by the best AI models (OpenAI, Claude, DeepSeek) and we can switch between them based on your needs for cost and quality."

**What to show**:
- Open the Swagger UI (`/docs`)
- Point out the three main endpoints: `/health`, `/chat`, `/switch-provider`

### Part 2: Simple Product Inquiry (3 minutes)

**What to say**:
> "Let me show you a typical customer interaction. A customer asks about finding a product."

**Demo steps**:
1. Click on `/chat` endpoint → "Try it out"
2. Add API key header: `X-API-Key: your-secure-key-change-this-in-production`
3. Use this request:
   ```json
   {
     "message": "I'm looking for a gold bracelet for a wedding gift under $200. What do you recommend?"
   }
   ```
4. Click "Execute"

**What to highlight**:
- Response time (usually < 2 seconds)
- Natural, helpful response
- Professional tone
- Asks clarifying questions if needed

### Part 3: Context-Aware Response (3 minutes)

**What to say**:
> "The agent becomes even more powerful when we provide it with your product catalog. Watch what happens when I give it specific product information."

**Demo steps**:
1. Use this request with context:
   ```json
   {
     "message": "Tell me about SKU-AYN-1234",
     "context": "Product: Elegant Gold Bracelet\\nSKU: AYN-1234\\nPrice: $175\\nMaterial: 18K Gold\\nDescription: Beautiful handcrafted bracelet, perfect for special occasions\\nAvailability: In stock, ships in 1-2 days"
   }
   ```
2. Click "Execute"

**What to highlight**:
- Agent uses the provided context
- Accurate price and details
- Cites the SKU
- Professional product description

### Part 4: Quote Generation (3 minutes)

**What to say**:
> "One of the most powerful features is automated quote generation. The agent can create professional sales emails on the spot."

**Demo steps**:
1. Use this request:
   ```json
   {
     "message": "Create a professional email recommending 2 gold bracelets for a wedding gift, including prices and a call-to-action",
     "context": "Product 1: Classic Gold Bracelet (SKU-AYN-100) - $150\\nProduct 2: Modern Gold Bracelet (SKU-AYN-200) - $180\\nBoth in stock, free shipping over $100"
   }
   ```
2. Click "Execute"

**What to highlight**:
- Professional email format
- Includes all product details
- Clear call-to-action
- Can be sent directly to customer

### Part 5: Provider Switching (2 minutes)

**What to say**:
> "We've built this with flexibility in mind. You can switch between AI providers based on your needs. OpenAI for best quality, Claude for complex reasoning, or DeepSeek for cost savings."

**Demo steps**:
1. Show current provider in previous responses (`"provider": "openai"`)
2. Use `/switch-provider` endpoint:
   ```json
   {
     "provider": "anthropic"
   }
   ```
3. Run another chat request to show it now uses Claude

**What to highlight**:
- No code changes needed
- Instant switching
- Cost optimization options
- Quality control

### Part 6: Security Features (2 minutes)

**What to say**:
> "Security is built-in from day one. All requests require authentication, we have rate limiting to prevent abuse, and we can redact sensitive information from logs."

**What to show**:
- API key requirement (try a request without the key → gets rejected)
- Rate limiting settings in `.env`
- CORS protection for allowed domains
- PII redaction option

## Closing (2 minutes)

**What to say**:
> "This is ready to deploy today. We can:
> 1. Integrate with your website in 1-2 days
> 2. Train it on your full product catalog
> 3. Add custom tools (inventory check, order tracking, etc.)
> 4. Deploy to your cloud or ours
> 
> The setup cost is minimal, and monthly costs depend on usage—typically $50-200/month for small to medium volume. You'll save much more in customer support time and increase conversions through instant, accurate responses."

**Call to action**:
> "Would you like to proceed with a 2-week pilot where we integrate this with 2-3 of your top product categories?"

## Post-Demo Materials to Share

Send the client:
1. This demo script (so they can try it themselves)
2. `README.md` (full documentation)
3. Cost estimate:
   - Setup: $500-1000 (integration + training)
   - Monthly: $50-200 (API costs)
   - Savings: 10-20 hours/month of support time

## Common Questions & Answers

**Q: "How accurate is it?"**
> A: With proper product context, accuracy is 95%+. We recommend a human review for complex quotes before sending, but simple FAQs are fully automated.

**Q: "Can it handle Arabic?"**
> A: Yes! All three providers (OpenAI, Claude, DeepSeek) support Arabic. We can configure bilingual responses.

**Q: "What if it gives wrong information?"**
> A: We implement strict guardrails—it only uses provided context, never makes up information, and can be set to defer to human support for uncertain cases.

**Q: "How long to go live?"**
> A: 1-2 days for basic integration, 1 week for full production deployment with all features.

**Q: "What about data privacy?"**
> A: We can deploy entirely on your infrastructure, or use enterprise agreements with providers. Customer data is never used for training. We can also use local models for complete data control.

---

**Success Metrics to Track**:
- Customer satisfaction (survey after interaction)
- Response time (target: <3 seconds)
- Resolution rate (% solved without human)
- Conversion rate (inquiries → purchases)
- Cost per interaction vs. human support
