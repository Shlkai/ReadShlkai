package io.github.shlkai.shikai;

import android.annotation.SuppressLint;
import android.app.Activity;
import android.content.ActivityNotFoundException;
import android.content.ContentValues;
import android.content.Intent;
import android.content.pm.ActivityInfo;
import android.view.HapticFeedbackConstants;
import android.view.KeyEvent;
import android.graphics.Color;
import android.net.Uri;
import android.os.Build;
import android.os.Bundle;
import android.os.Environment;
import android.provider.MediaStore;
import android.view.View;
import android.view.ViewGroup;
import android.view.Window;
import android.view.WindowManager;
import android.webkit.JavascriptInterface;
import android.webkit.ValueCallback;
import android.webkit.WebChromeClient;
import android.webkit.WebResourceError;
import android.webkit.WebResourceRequest;
import android.webkit.WebSettings;
import android.webkit.WebView;
import android.webkit.WebViewClient;
import android.widget.FrameLayout;
import android.widget.Toast;

import java.io.File;
import java.io.FileOutputStream;
import java.io.OutputStream;
import java.nio.charset.StandardCharsets;

/**
 * O app Shikai é só uma janela para o site publicado no GitHub Pages.
 * Assim, toda atualização do site chega no app sozinha, sem baixar um APK novo.
 */
public class MainActivity extends Activity {
    static final String HOST = "shlkai.github.io";
    static final String HOME = "https://shlkai.github.io/ReadShlkai/";
    static final int PICK_FILES = 1;

    WebView web;
    FrameLayout root;
    View fullView;
    WebChromeClient.CustomViewCallback fullCb;
    ValueCallback<Uri[]> pickCb;
    volatile boolean volKeys = false;
    boolean immersive = false;

    @SuppressLint({"SetJavaScriptEnabled", "JavascriptInterface"})
    @Override
    protected void onCreate(Bundle saved) {
        super.onCreate(saved);
        root = new FrameLayout(this);
        web = new WebView(this);
        web.setBackgroundColor(Color.TRANSPARENT); // a tela de abertura (logo) aparece até o site desenhar
        root.addView(web, new FrameLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.MATCH_PARENT));
        setContentView(root);

        WebSettings s = web.getSettings();
        s.setJavaScriptEnabled(true);
        s.setDomStorageEnabled(true);
        s.setDatabaseEnabled(true);
        s.setMediaPlaybackRequiresUserGesture(false);
        s.setAllowFileAccess(false);
        s.setAllowContentAccess(true);
        s.setLoadWithOverviewMode(true);
        s.setUseWideViewPort(true);
        s.setSupportZoom(false);
        s.setBuiltInZoomControls(false);
        s.setUserAgentString(s.getUserAgentString() + " ShikaiApp/1");

        web.addJavascriptInterface(new Ponte(), "ShikaiAndroid");
        web.setWebViewClient(new Cliente());
        web.setWebChromeClient(new Cromo());
        web.setDownloadListener((url, ua, cd, mime, len) -> abrirFora(url));

        if (saved != null) web.restoreState(saved);
        else web.loadUrl(urlDoIntent(getIntent()));
    }

    /** Link de convite (https://…#convite=… ou shikai://convite/CODIGO) vira o endereço certo do site. */
    String urlDoIntent(Intent it) {
        String hash = hashDoIntent(it);
        return hash == null ? HOME : HOME + "#" + hash;
    }

    String hashDoIntent(Intent it) {
        Uri u = it == null ? null : it.getData();
        if (u == null) return null;
        if ("shikai".equals(u.getScheme())) {
            if ("acao".equals(u.getHost()) && u.getLastPathSegment() != null) return "acao=" + Uri.encode(u.getLastPathSegment());
            String c = u.getLastPathSegment();
            if (c == null) c = u.getHost();
            return c == null ? null : "codigo=" + Uri.encode(c);
        }
        String f = u.getEncodedFragment();
        return f != null && (f.startsWith("convite=") || f.startsWith("codigo=")) ? f : null;
    }

    @Override
    protected void onNewIntent(Intent it) {
        super.onNewIntent(it);
        String hash = hashDoIntent(it);
        if (hash != null) web.evaluateJavascript("location.hash=" + jsStr(hash), null);
    }

    static String jsStr(String v) {
        return "'" + v.replace("\\", "\\\\").replace("'", "\\'") + "'";
    }

    @Override
    protected void onSaveInstanceState(Bundle out) {
        super.onSaveInstanceState(out);
        web.saveState(out);
    }

    @Override
    protected void onPause() { super.onPause(); web.onPause(); }

    @Override
    protected void onResume() { super.onResume(); web.onResume(); }

    /** Botões de volume viram a página enquanto o leitor está aberto (opção no leitor). */
    @Override
    public boolean dispatchKeyEvent(KeyEvent e) {
        int k = e.getKeyCode();
        if (volKeys && (k == KeyEvent.KEYCODE_VOLUME_DOWN || k == KeyEvent.KEYCODE_VOLUME_UP)) {
            if (e.getAction() == KeyEvent.ACTION_DOWN)
                web.evaluateJavascript("window.shikaiKey && shikaiKey('" + (k == KeyEvent.KEYCODE_VOLUME_DOWN ? "next" : "prev") + "')", null);
            return true;
        }
        return super.dispatchKeyEvent(e);
    }

    @Override
    public void onWindowFocusChanged(boolean has) {
        super.onWindowFocusChanged(has);
        if (has && immersive) esconderBarras(true);
    }

    @Override
    public void onBackPressed() {
        if (fullView != null) { sairTelaCheia(); return; }
        web.evaluateJavascript("(window.shikaiBack && window.shikaiBack()) ? 'ok' : ''", r -> {
            if (r != null && r.contains("ok")) return;
            if (web.canGoBack()) web.goBack();
            else moveTaskToBack(true);
        });
    }

    void abrirFora(String url) {
        try { startActivity(new Intent(Intent.ACTION_VIEW, Uri.parse(url))); }
        catch (ActivityNotFoundException e) { Toast.makeText(this, "Não há app para abrir esse link.", Toast.LENGTH_SHORT).show(); }
    }

    class Cliente extends WebViewClient {
        @Override
        public boolean shouldOverrideUrlLoading(WebView v, WebResourceRequest req) {
            Uri u = req.getUrl();
            String p = u.getPath() == null ? "" : u.getPath();
            if ("https".equals(u.getScheme()) && HOST.equals(u.getHost()) && p.startsWith("/ReadShlkai")) return false;
            abrirFora(u.toString());
            return true;
        }

        @Override
        public void onReceivedError(WebView v, WebResourceRequest req, WebResourceError err) {
            if (!req.isForMainFrame()) return;
            String html = "<!doctype html><meta name=viewport content='width=device-width,initial-scale=1'>"
                + "<body style='margin:0;background:#111513;color:#e8e4dc;font:16px sans-serif;display:grid;place-items:center;height:100vh;text-align:center'>"
                + "<div style='padding:24px'><h2 style='margin:0 0 8px'>Sem internet</h2>"
                + "<p style='color:#9a958c;margin:0 0 20px'>Na primeira vez, o Shikai precisa de internet para abrir. Depois ele abre mesmo offline.</p>"
                + "<button onclick=\"location.href='" + HOME + "'\" style='font:600 16px sans-serif;padding:12px 24px;border:0;border-radius:99px;background:#d8f34a;color:#111'>Tentar de novo</button></div>";
            v.loadDataWithBaseURL(HOME, html, "text/html", "utf-8", HOME);
        }
    }

    class Cromo extends WebChromeClient {
        @Override
        public boolean onShowFileChooser(WebView v, ValueCallback<Uri[]> cb, FileChooserParams params) {
            if (pickCb != null) pickCb.onReceiveValue(null);
            pickCb = cb;
            Intent it = new Intent(Intent.ACTION_GET_CONTENT);
            it.addCategory(Intent.CATEGORY_OPENABLE);
            it.setType("*/*"); // .cbr não tem tipo conhecido no Android; o Shikai reconhece pelo conteúdo
            it.putExtra(Intent.EXTRA_ALLOW_MULTIPLE, params.getMode() == FileChooserParams.MODE_OPEN_MULTIPLE);
            try { startActivityForResult(Intent.createChooser(it, "Escolher arquivos"), PICK_FILES); }
            catch (ActivityNotFoundException e) { pickCb = null; cb.onReceiveValue(null); return false; }
            return true;
        }

        @Override
        public void onShowCustomView(View view, CustomViewCallback cb) {
            if (fullView != null) { cb.onCustomViewHidden(); return; }
            fullView = view; fullCb = cb;
            root.addView(view, new FrameLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.MATCH_PARENT));
            esconderBarras(true);
        }

        @Override
        public void onHideCustomView() { sairTelaCheia(); }
    }

    void sairTelaCheia() {
        if (fullView == null) return;
        root.removeView(fullView);
        fullView = null;
        if (fullCb != null) fullCb.onCustomViewHidden();
        fullCb = null;
        esconderBarras(false);
    }

    @SuppressWarnings("deprecation")
    void esconderBarras(boolean sim) {
        Window w = getWindow();
        w.getDecorView().setSystemUiVisibility(sim
            ? View.SYSTEM_UI_FLAG_FULLSCREEN | View.SYSTEM_UI_FLAG_HIDE_NAVIGATION | View.SYSTEM_UI_FLAG_IMMERSIVE_STICKY | View.SYSTEM_UI_FLAG_LAYOUT_FULLSCREEN | View.SYSTEM_UI_FLAG_LAYOUT_HIDE_NAVIGATION | View.SYSTEM_UI_FLAG_LAYOUT_STABLE
            : 0);
    }

    @Override
    protected void onActivityResult(int req, int res, Intent data) {
        super.onActivityResult(req, res, data);
        if (req != PICK_FILES || pickCb == null) return;
        Uri[] out = null;
        if (res == RESULT_OK && data != null) {
            if (data.getClipData() != null) {
                int n = data.getClipData().getItemCount();
                out = new Uri[n];
                for (int i = 0; i < n; i++) out[i] = data.getClipData().getItemAt(i).getUri();
            } else if (data.getData() != null) {
                out = new Uri[]{data.getData()};
            }
        }
        pickCb.onReceiveValue(out);
        pickCb = null;
    }

    /** Funções que o site chama quando está dentro do app (window.ShikaiAndroid). */
    class Ponte {
        @JavascriptInterface
        public boolean isTablet() { return getResources().getConfiguration().smallestScreenWidthDp >= 600; }

        /** Código da biblioteca embutido no APK (segredo do GitHub na hora de gerar). */
        @JavascriptInterface
        public String codigo() { return getString(R.string.codigo); }

        @JavascriptInterface
        public void haptic(int ms) {
            runOnUiThread(() -> web.performHapticFeedback(ms >= 15 ? HapticFeedbackConstants.LONG_PRESS : HapticFeedbackConstants.KEYBOARD_TAP));
        }

        /** Leitor ocupa a tela inteira (some a barra de status e a de navegação). */
        @JavascriptInterface
        public void immersive(boolean on) { runOnUiThread(() -> { immersive = on; if (fullView == null) esconderBarras(on); }); }

        @JavascriptInterface
        public void reader(boolean volumeKeys) { volKeys = volumeKeys; }

        @JavascriptInterface
        public void orient(String v) {
            runOnUiThread(() -> setRequestedOrientation("portrait".equals(v) ? ActivityInfo.SCREEN_ORIENTATION_SENSOR_PORTRAIT
                : "landscape".equals(v) ? ActivityInfo.SCREEN_ORIENTATION_SENSOR_LANDSCAPE : ActivityInfo.SCREEN_ORIENTATION_UNSPECIFIED));
        }

        /** Cor das barras do sistema acompanha o tema do app. */
        @JavascriptInterface
        public void bars(String color, boolean light) {
            runOnUiThread(() -> {
                try {
                    int c = Color.parseColor(color.length() == 4 ? "#" + color.charAt(1) + color.charAt(1) + color.charAt(2) + color.charAt(2) + color.charAt(3) + color.charAt(3) : color);
                    Window w = getWindow(); w.setStatusBarColor(c); w.setNavigationBarColor(c);
                    if (!immersive) {
                        int f = 0;
                        if (light) { f |= View.SYSTEM_UI_FLAG_LIGHT_STATUS_BAR; if (Build.VERSION.SDK_INT >= 26) f |= View.SYSTEM_UI_FLAG_LIGHT_NAVIGATION_BAR; }
                        w.getDecorView().setSystemUiVisibility(f);
                    }
                    root.setBackgroundColor(c);
                } catch (Exception e) { }
            });
        }

        @JavascriptInterface
        public void share(String text) {
            runOnUiThread(() -> { Intent it = new Intent(Intent.ACTION_SEND); it.setType("text/plain"); it.putExtra(Intent.EXTRA_TEXT, text); startActivity(Intent.createChooser(it, "Compartilhar")); });
        }

        @JavascriptInterface
        public void awake(boolean on) {
            runOnUiThread(() -> {
                if (on) getWindow().addFlags(WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON);
                else getWindow().clearFlags(WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON);
            });
        }

        /** Salva a cópia de segurança (JSON) na pasta Downloads. */
        @JavascriptInterface
        public void save(String text, String name) {
            String msg;
            try {
                byte[] bytes = text.getBytes(StandardCharsets.UTF_8);
                if (Build.VERSION.SDK_INT >= 29) {
                    ContentValues cv = new ContentValues();
                    cv.put(MediaStore.Downloads.DISPLAY_NAME, name);
                    cv.put(MediaStore.Downloads.MIME_TYPE, "application/json");
                    Uri u = getContentResolver().insert(MediaStore.Downloads.EXTERNAL_CONTENT_URI, cv);
                    try (OutputStream os = getContentResolver().openOutputStream(u)) { os.write(bytes); }
                    msg = "Cópia salva em Downloads: " + name;
                } else {
                    File dir = getExternalFilesDir(Environment.DIRECTORY_DOWNLOADS);
                    File f = new File(dir, name);
                    try (FileOutputStream os = new FileOutputStream(f)) { os.write(bytes); }
                    msg = "Cópia salva em " + f.getAbsolutePath();
                }
            } catch (Exception e) {
                msg = "Não consegui salvar a cópia.";
            }
            final String m = msg;
            runOnUiThread(() -> Toast.makeText(MainActivity.this, m, Toast.LENGTH_LONG).show());
        }
    }
}
