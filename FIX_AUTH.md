# 解决 GitHub 认证问题

## 问题

推送时出现错误：
```
Permission to wen-00/photo-tool.git denied to Felixbug23
```

这是因为系统使用了错误的 GitHub 账户凭据。

## 解决方案

### 方案 1: 使用 Personal Access Token（推荐，最简单）

1. **生成 Token**
   - 访问：https://github.com/settings/tokens
   - 点击 "Generate new token" → "Generate new token (classic)"
   - Token name: `photo-tool-push`
   - Expiration: 选择 "No expiration" 或设置一个较长的期限
   - 勾选权限：`repo`（完整仓库访问权限）
   - 点击 "Generate token"
   - **重要**：立即复制 token（只显示一次）

2. **使用 Token 推送**
   ```bash
   cd /Users/songwen/Desktop/photo-tool
   git push -u origin main
   ```
   - 用户名：输入 `wen-00`
   - 密码：**粘贴你的 token**（不是 GitHub 密码）

3. **或者使用 token 直接推送（避免交互）**
   ```bash
   git remote set-url origin https://YOUR_TOKEN@github.com/wen-00/photo-tool.git
   git push -u origin main
   ```
   将 `YOUR_TOKEN` 替换为你的实际 token

### 方案 2: 清除旧的凭据并使用新账户

1. **清除 macOS Keychain 中的旧凭据**
   ```bash
   git credential-osxkeychain erase
   host=github.com
   protocol=https
   ```
   然后按两次回车

2. **或者手动删除**
   - 打开 "钥匙串访问" (Keychain Access)
   - 搜索 "github.com"
   - 删除所有相关的凭据

3. **重新推送**
   ```bash
   git push -u origin main
   ```
   这次会提示输入用户名和密码，使用 `wen-00` 和你的 token

### 方案 3: 使用 SSH（长期推荐）

1. **检查是否已有 SSH 密钥**
   ```bash
   ls -al ~/.ssh
   ```
   如果看到 `id_ed25519` 或 `id_rsa`，说明已有密钥

2. **如果没有，生成新的 SSH 密钥**
   ```bash
   ssh-keygen -t ed25519 -C "your_email@example.com"
   ```
   按回车使用默认路径，可以设置密码或留空

3. **复制公钥**
   ```bash
   cat ~/.ssh/id_ed25519.pub
   ```
   复制输出的内容

4. **添加到 GitHub**
   - 访问：https://github.com/settings/keys
   - 点击 "New SSH key"
   - Title: `MacBook`（或任何描述性名称）
   - Key: 粘贴刚才复制的公钥
   - 点击 "Add SSH key"

5. **更新远程仓库地址为 SSH**
   ```bash
   cd /Users/songwen/Desktop/photo-tool
   git remote set-url origin git@github.com:wen-00/photo-tool.git
   ```

6. **测试 SSH 连接**
   ```bash
   ssh -T git@github.com
   ```
   应该看到：`Hi wen-00! You've successfully authenticated...`

7. **推送代码**
   ```bash
   git push -u origin main
   ```

## 快速命令（方案 1 - Token）

如果你已经生成了 token，直接运行：

```bash
cd /Users/songwen/Desktop/photo-tool

# 方法 A: 使用 token 在 URL 中（一次性）
git remote set-url origin https://YOUR_TOKEN@github.com/wen-00/photo-tool.git
git push -u origin main

# 方法 B: 交互式输入（推荐，更安全）
git remote set-url origin https://github.com/wen-00/photo-tool.git
git push -u origin main
# 用户名: wen-00
# 密码: 粘贴你的 token
```

## 验证推送成功

推送成功后，访问 https://github.com/wen-00/photo-tool 应该能看到所有代码文件。

## 需要帮助？

如果遇到问题，请告诉我具体的错误信息。

