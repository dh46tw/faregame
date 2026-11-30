# FareGame 網站・開發筆記

FareGame 的產品介紹與隱私權政策，純靜態 HTML，部署在 GitHub Pages。

## 結構

```
index.html              產品介紹
privacy/index.html      隱私權政策（填入 Google Play Console 的網址）
404.html                找不到頁面（樣式內嵌，任何深度的網址都能顯示）
assets/css/
  tokens.css            色彩、字型、尺寸變數
  base.css              重設、排版、頁首、頁尾
  components.css        液晶數字、表頭、功能鍵、按鈕、手機外框、紙張
  home.css              首頁版面
  privacy.css           隱私權政策版面與列印樣式
assets/js/meter.js      首屏表頭的時鐘與跳表動畫
assets/fonts/           Noto Sans TC、Share Tech Mono 子集（OFL 授權）
assets/img/             截圖、圖示、OG 分享圖
tools/subset_fonts.py   重新產生字型子集
.nojekyll               不經 Jekyll 處理
```

## 部署

1. 推上 GitHub。
2. Settings › Pages › Build and deployment：Source 選「Deploy from a branch」，Branch 選 `main`、資料夾 `/ (root)`。
3. 網址為 `https://dh46tw.github.io/<repo>/`，隱私權政策為 `https://dh46tw.github.io/<repo>/privacy/`。

全站連結都是相對路徑，repo 改名不影響。只有 `index.html` 與 `privacy/index.html` 的 `canonical`、`og:url`、`og:image` 寫的是完整網址，repo 名稱不是 `tw-taxi-meter-site` 時要一併替換。

## 修改文字之後

字型只收錄頁面上用到的字。改了文字、出現新的字時，重新產生子集，否則新字會改用系統字型顯示：

```sh
pip install fonttools brotli
python tools/subset_fonts.py <NotoSansTC[wght].ttf> <ShareTechMono-Regular.ttf>
```

字型原檔：[google/fonts](https://github.com/google/fonts) 的 `ofl/notosanstc`、`ofl/sharetechmono`。

## 上架之後

把首頁首屏的「Google Play 即將推出」改成商店連結，並把 `.badge` 的「即將推出」字樣拿掉。
