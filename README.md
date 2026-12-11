# AI 圖並列比較器（上線版）

純靜態網站，沒有伺服器程式、沒有資料庫。圖片只在使用者自己的瀏覽器裡處理，不會上傳。

## 資料夾內容

- `public/index.html`：網站本體（跟離線版是同一個檔案）
- `public/_headers`：安全設定，禁止頁面連到任何外部網址、禁止被別的網站嵌入
- `wrangler.jsonc`：Cloudflare Workers 的設定，只負責送出 `public` 裡的檔案
- `build.py`：改過 `public/index.html` 的程式後，部署前要先跑 `python3 build.py`

## 部署到 Cloudflare Workers

**方法一：跟「週末小旅行籤」一樣，用 GitHub**

1. 在 GitHub 建一個新的 repo，把這個資料夾裡的全部檔案放進去。
2. 到 Cloudflare 控制台的 Workers & Pages，建立新的應用程式，選擇從 GitHub 匯入這個 repo。
3. 建置指令留空，部署指令用預設的 `npx wrangler deploy`。
4. 部署完成後會拿到一個 workers.dev 網址。之後 push 到 GitHub 就會自動更新。

**方法二：直接用指令**

在這個資料夾裡執行：

```
npx wrangler login
npx wrangler deploy
```

## 上線後檢查

1. 用電腦和手機打開網址，加入 2～3 張圖，試下載 PNG、下載輪播組、分享。
2. 打開瀏覽器開發者工具的 Console，確認沒有紅色的「Content Security Policy」錯誤。

## 之後要改版

1. 修改 `public/index.html`。
2. 執行 `python3 build.py`（沒跑的話，瀏覽器會擋下改過的程式，頁面會壞掉）。
3. 再部署一次。
