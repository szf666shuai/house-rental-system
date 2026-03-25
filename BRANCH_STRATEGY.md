# Git 分支管理策略

## 分支模型

本项目采用 **Git Flow** 简化版分支管理策略，适合团队协作开发。

## 分支类型

### 1. main 分支（主分支）
- **用途**：存放生产环境的稳定代码
- **保护**：受保护分支，不能直接推送
- **更新方式**：只能通过合并请求（Pull Request）更新
- **版本标签**：每次发布新版本时打标签（v1.0.0, v1.1.0 等）

### 2. develop 分支（开发分支）
- **用途**：日常开发集成分支
- **来源**：从 main 分支创建
- **合并**：功能分支开发完成后合并到此分支
- **发布**：准备发布时合并到 main 分支

### 3. feature 分支（功能分支）
- **命名格式**：`feature/功能名称-开发者姓名`
- **用途**：每个组员开发新功能时使用
- **来源**：从 develop 分支创建
- **合并**：开发完成后合并回 develop 分支
- **示例**：
  - `feature/user-auth-zhangsan`
  - `feature/house-management-lisi`
  - `feature/search-wangwu`

### 4. bugfix 分支（修复分支）
- **命名格式**：`bugfix/问题描述-开发者姓名`
- **用途**：修复测试阶段发现的 bug
- **来源**：从 develop 分支创建
- **合并**：修复完成后合并回 develop 分支

### 5. hotfix 分支（紧急修复分支）
- **命名格式**：`hotfix/问题描述-开发者姓名`
- **用途**：生产环境紧急问题修复
- **来源**：从 main 分支创建
- **合并**：修复完成后同时合并到 main 和 develop 分支

## 团队协作流程

### 开发新功能流程

```bash
# 1. 切换到 develop 分支并更新
git checkout develop
git pull origin develop

# 2. 创建自己的功能分支
git checkout -b feature/功能名称 -姓名

# 3. 进行开发并提交
git add .
git commit -m "feat: 实现功能描述"

# 4. 推送到远程仓库
git push origin feature/功能名称 -姓名

# 5. 开发完成后，创建 Pull Request 合并到 develop 分支
# 6. 等待代码审查通过后合并
```

### 提交信息规范

**格式**：`类型：描述`

**类型说明**：
- `feat`：新功能
- `fix`：修复 bug
- `docs`：文档更新
- `style`：代码格式调整
- `refactor`：代码重构
- `test`：测试相关
- `chore`：构建/工具链相关

**示例**：
```bash
git commit -m "feat: 实现用户登录功能"
git commit -m "fix: 修复房源搜索分页错误"
git commit -m "docs: 更新 API 接口文档"
```

## 推荐的任务分配

### 组员 A - 用户认证模块
```bash
feature/user-auth-姓名
- 用户注册
- 用户登录
- 密码找回
- 双因素认证
```

### 组员 B - 房源管理模块
```bash
feature/house-management-姓名
- 房源发布
- 房源编辑
- 房源删除
- 房源状态管理
- 图片视频上传
```

### 组员 C - 搜索功能模块
```bash
feature/search-姓名
- 按地区搜索
- 按户型搜索
- 智能推荐
- 搜索筛选
```

### 组员 D - 租赁管理模块
```bash
feature/rental-姓名
- 预约看房
- 电子合同
- 租金支付
- 合同管理
```

### 组员 E - 消息与新闻模块
```bash
feature/message-news-姓名
- 在线留言
- 智能代理回复
- 新闻发布
- 新闻管理
```

### 组员 F - 维修投诉模块
```bash
feature/maintenance-complaint-姓名
- 维修申请
- 维修处理
- 投诉提交
- 投诉处理
```

## Git 配置建议

### 首次使用 Git 时的配置

```bash
# 配置用户信息
git config --global user.name "你的姓名"
git config --global user.email "你的邮箱@example.com"

# 配置默认分支
git config --global init.defaultBranch main

# 配置凭证缓存（避免每次推送都输入密码）
git config --global credential.helper cache
```

### .gitconfig 快捷配置（可选）

```ini
[alias]
    co = checkout
    br = branch
    st = status
    ci = commit
    last = log -1 HEAD
    unstage = reset HEAD --
```

## 冲突解决

### 遇到冲突时的处理步骤

```bash
# 1. 拉取最新代码
git pull origin develop

# 2. 如果有冲突，Git 会提示
# 3. 打开冲突文件，手动解决冲突标记
# <<<<<<< HEAD
# 你的代码
# =======
# 其他人的代码
# >>>>>>> develop

# 4. 解决后标记为已解决
git add 冲突文件

# 5. 完成合并
git commit
```

## 最佳实践

### ✅ 应该做的

1. **频繁提交**：小步快跑，每次提交只做一个改动
2. **及时更新**：每天开始工作前先拉取最新代码
3. **清晰描述**：提交信息要清楚说明做了什么
4. **代码审查**：合并前请求他人审查代码
5. **测试验证**：合并前确保功能正常工作
6. **删除旧分支**：合并后删除已完成的 feature 分支

### ❌ 不应该做的

1. **不要直接推送 main 分支**
2. **不要在公共分支上强制推送（git push -f）**
3. **不要提交大文件（超过 10MB）**
4. **不要提交敏感信息（密码、密钥等）**
5. **不要长期不合并（feature 分支不应超过 1 周）**

## 分支命名示例

### 正确的命名
```
feature/user-auth-zhangsan
feature/house-crud-lisi
feature/search-by-district-wangwu
bugfix/login-error-zhangsan
hotfix/payment-bug-lisi
```

### 错误的命名
```
feature/test
feature/new-feature
fix-bug
zhangsan-branch
temp
```

## 常用 Git 命令速查

```bash
# 查看分支
git branch                    # 本地分支
git branch -r                 # 远程分支
git branch -a                 # 所有分支

# 创建和切换分支
git checkout -b feature/name  # 创建并切换
git checkout branch-name      # 切换分支
git switch branch-name        # 切换分支（新版 Git）

# 合并分支
git merge branch-name         # 合并指定分支到当前分支

# 查看状态和日志
git status                    # 查看文件状态
git log --oneline --graph     # 图形化查看提交历史
git diff                      # 查看改动

# 撤销操作
git reset --soft HEAD~1       # 撤销最后一次提交（保留改动）
git reset --hard HEAD~1       # 完全撤销最后一次提交
git checkout -- file          # 撤销文件修改

# 暂存改动
git stash                     # 暂存当前改动
git stash pop                 # 恢复暂存的改动
git stash list                # 查看暂存列表
```

## 发布流程

### 版本发布步骤

```bash
# 1. 从 develop 分支创建发布分支
git checkout -b release/v1.0.0 develop

# 2. 进行最后的测试和 bug 修复

# 3. 合并到 main 分支
git checkout main
git merge --no-ff release/v1.0.0

# 4. 打标签
git tag -a v1.0.0 -m "发布版本 1.0.0"

# 5. 合并回 develop 分支
git checkout develop
git merge --no-ff release/v1.0.0

# 6. 删除发布分支
git branch -d release/v1.0.0

# 7. 推送标签
git push origin v1.0.0
```

## 问题排查

### 常见问题

**Q: 不小心提交到了 main 分支怎么办？**
```bash
# 1. 创建新分支保存当前改动
git branch feature/emergency-save

# 2. 重置 main 分支
git checkout main
git reset --hard origin/main

# 3. 切换到新分支继续开发
git checkout feature/emergency-save
```

**Q: 如何查看谁修改了某段代码？**
```bash
git blame 文件名
```

**Q: 如何回滚到某个历史版本？**
```bash
# 查看提交历史
git log --oneline

# 回滚（会创建新的回滚提交）
git revert 提交 ID
```

## 联系信息

如有 Git 使用问题，请在团队群中询问或查看 Git 官方文档：
- 中文文档：https://git-scm.com/book/zh/v2
- 图形化工具：SourceTree, GitKraken, VS Code Git 插件
