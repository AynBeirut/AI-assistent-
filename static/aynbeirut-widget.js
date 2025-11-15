(function(){
  try{
    var script = document.currentScript || (function(){
      var s = document.getElementsByTagName('script');
      return s[s.length-1];
    })();
    var src = script && script.src ? script.src : window.location.origin + '/static/aynbeirut-widget.js';
    var base = new URL(src).origin; // server origin hosting the widget
    var panelUrl = script.getAttribute('data-url') || (base + '/chat-widget');
    var position = (script.getAttribute('data-position') || 'right').toLowerCase(); // 'right' | 'left'
    var theme = (script.getAttribute('data-theme') || 'blue').toLowerCase();

    // Styles
    var css = '\n'
      + '.abw-btn{position:fixed;z-index:2147483000;width:56px;height:56px;border-radius:50%;display:flex;align-items:center;justify-content:center;'
      + 'box-shadow:0 10px 24px rgba(0,0,0,0.18);cursor:pointer;color:#fff;transition:transform .15s ease,box-shadow .2s ease;}\'
      + '.abw-btn:hover{transform:translateY(-2px);box-shadow:0 14px 28px rgba(0,0,0,0.2)}\'
      + '.abw-panel{position:fixed;z-index:2147483000;width:360px;height:520px;max-width:92vw;max-height:80vh;border-radius:16px;overflow:hidden;box-shadow:0 20px 48px rgba(0,0,0,0.28);background:#fff;display:none;}\'
      + '.abw-iframe{border:0;width:100%;height:100%;display:block}\'
      + '.abw-close{position:absolute;top:8px;right:8px;background:rgba(0,0,0,0.5);color:#fff;border:none;border-radius:8px;padding:6px 8px;font-size:12px;cursor:pointer}\'
      + '.abw-badge{position:absolute;bottom:64px;right:0;left:auto;font-family:system-ui,-apple-system,Segoe UI,Roboto,Arial;font-size:11px;color:#6b7280;background:#fff;padding:4px 8px;border-radius:8px 0 0 8px;box-shadow:0 4px 12px rgba(0,0,0,0.12);display:none}\'
      + '.abw-left{left:20px;right:auto}\'
      + '.abw-right{right:20px;left:auto}\'
      + '.abw-bottom{bottom:20px}\'
      + '.abw-gradient-blue{background:linear-gradient(135deg,#0B4F6C 0%,#1C7ED6 100%)}\'
      + '.abw-logo{width:28px;height:28px;border-radius:8px;overflow:hidden;background:#fff;display:flex;align-items:center;justify-content:center}\'
      + '.abw-logo img{width:100%;height:100%;object-fit:contain}\';

    var style = document.createElement('style');
    style.type = 'text/css';
    style.appendChild(document.createTextNode(css.replace(/\\'/g, "")));
    document.head.appendChild(style);

    // Button
    var btn = document.createElement('div');
    btn.className = 'abw-btn abw-bottom ' + (position === 'left' ? 'abw-left' : 'abw-right') + ' ' + (theme === 'blue' ? 'abw-gradient-blue' : 'abw-gradient-blue');
    btn.setAttribute('aria-label','Open AynBeirut Assistant');
    btn.innerHTML = '<div class="abw-logo"><img src="'+ base +'/assets/brand/logo-primary.png" alt="AB" onerror="this.style.display=\'none\'; this.parentElement.textContent=\'AB\'; this.parentElement.style.color=\'#0B4F6C\';"></div>';
    document.body.appendChild(btn);

    // Panel
    var panel = document.createElement('div');
    panel.className = 'abw-panel abw-bottom ' + (position === 'left' ? 'abw-left' : 'abw-right');
    var iframe = document.createElement('iframe');
    iframe.className = 'abw-iframe';
    iframe.allow = 'clipboard-write;';
    iframe.src = panelUrl; // e.g., https://your-server/chat-widget
    var close = document.createElement('button');
    close.className = 'abw-close';
    close.textContent = 'Close';
    close.onclick = function(){ panel.style.display = 'none'; };
    panel.appendChild(iframe);
    panel.appendChild(close);
    document.body.appendChild(panel);

    // Open/close
    var opened = false;
    btn.addEventListener('click', function(){
      opened = !opened;
      panel.style.display = opened ? 'block' : 'none';
    });

    // Optional badge (hidden by default)
    var badge = document.createElement('div');
    badge.className = 'abw-badge ' + (position === 'left' ? 'abw-left' : 'abw-right');
    badge.textContent = 'AynBeirut Assistant';
    // document.body.appendChild(badge);
  }catch(e){
    console && console.warn && console.warn('AynBeirut widget init failed:', e);
  }
})();
