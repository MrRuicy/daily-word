# 📚 每日背单词应用

基于 SM-2 间隔重复算法的英语单词学习应用

## 核心功能

✅ **SM-2 算法** - 科学的间隔重复记忆算法  
✅ **音频发音** - 浏览器原生 TTS，自动朗读单词  
✅ **本地存储** - localStorage 保存学习进度  
✅ **四级词库** - 50个四级高频词汇（可扩展）  
✅ **卡片学习** - 先看单词 → 显示释义 → 自评掌握度

## 快速开始

### 方式1：本地 HTTP 服务器（推荐）

```bash
# 进入项目目录
cd d:/AI_Project/daily-word

# 启动 Python HTTP 服务器
python -m http.server 8000

# 浏览器访问
http://localhost:8000
```

### 方式2：浏览器扩展（避免 CORS）

安装 Chrome 扩展 "Web Server for Chrome" 或 "Live Server" VSCode 插件

## 文件结构

```
daily-word/
├── index.html              # 主页面
├── app.js                  # 核心逻辑（SM-2 算法）
├── style.css               # 样式
├── words-cet4-full.json    # 词库文件（50词）
├── test.html               # 学习进度查看器
├── check-setup.html        # 应用调试工具
└── generate_words.py       # 词库生成脚本
```

## 使用流程

1. **开始学习** - 点击"开始背单词"按钮
2. **看单词** - 屏幕显示英文单词，自动发音
3. **回忆释义** - 先尝试回忆单词意思
4. **显示答案** - 点击"显示释义"查看音标、释义、例句
5. **自评掌握** - 选择"不认识"、"模糊"或"熟练"
6. **继续学习** - 自动进入下一个单词

## 学习机制

- **每日新词**：10个新单词
- **复习旧词**：到期需要复习的单词
- **复习间隔**：
  - 不认识 → 1天后
  - 模糊/熟练 → 1天 → 6天 → 指数增长
  - 连续答对 → 间隔越来越长

## 调试工具

### 查看学习进度
打开 `test.html` 查看每个单词的：
- 连续答对次数
- 复习间隔
- 难度系数
- 下次复习时间

### 应用诊断
打开 `check-setup.html` 检测：
- 词库文件加载
- localStorage 可用性
- 语音 API 状态
- 资源文件完整性

## 扩展词库

### 方法1：手动添加
编辑 `words-cet4-full.json`，按格式添加：
```json
{
  "word": "example",
  "phonetic": "/ɪɡˈzɑːmpl/",
  "definition": "n. 例子；榜样",
  "example": "This is an example sentence.",
  "level": "cet4"
}
```

### 方法2：使用开源词典
推荐 ECDICT（含音标、释义、例句）：
https://github.com/skywind3000/ECDICT

下载 CSV 文件后，用 Python 脚本转换为 JSON 格式。

### 方法3：运行生成脚本
```bash
python generate_words.py
```

## 技术架构

- **前端框架**：原生 JavaScript（零依赖）
- **样式**：原生 CSS
- **存储**：localStorage
- **发音**：Web Speech API
- **算法**：SM-2 间隔重复

## 浏览器兼容性

- ✅ Chrome/Edge 80+
- ✅ Firefox 75+
- ✅ Safari 14+
- ⚠️ 需要启用 JavaScript
- ⚠️ 需要通过 HTTP(S) 访问（fetch API 限制）

## 下一步优化建议

### 短期
- [ ] 添加更多词库（扩展到 4500 词）
- [ ] 支持自定义每日新词数量
- [ ] 添加学习统计图表
- [ ] 错词本功能

### 中期
- [ ] 打卡日历（连续学习天数）
- [ ] 导入自定义词表
- [ ] 数据导出/导入
- [ ] 暗黑模式

### 长期
- [ ] 云端同步（Supabase/Firebase）
- [ ] 账号体系
- [ ] 打卡分享功能
- [ ] 移植为小程序/App

## 常见问题

**Q: 为什么词库加载失败？**  
A: 需要通过 HTTP 服务器访问，不能直接双击 HTML 文件。

**Q: 为什么没有发音？**  
A: 检查浏览器是否支持 Web Speech API，部分浏览器需要用户交互后才能播放语音。

**Q: 学习记录保存在哪里？**  
A: 保存在浏览器 localStorage，清除浏览器数据会丢失。

**Q: 如何重置学习进度？**  
A: 打开 `check-setup.html`，点击"清空学习记录"按钮。

## 许可证

MIT License - 自由使用、修改、分发

## 贡献

欢迎提交 Issue 和 Pull Request
