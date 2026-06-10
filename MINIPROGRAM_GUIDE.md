# 微信小程序版本 - 项目结构

```
daily-word-miniprogram/
├── pages/                      # 页面目录
│   ├── index/                  # 首页（欢迎页）
│   │   ├── index.wxml
│   │   ├── index.wxss
│   │   ├── index.js
│   │   └── index.json
│   │
│   ├── study/                  # 学习页（卡片）
│   │   ├── study.wxml
│   │   ├── study.wxss
│   │   ├── study.js
│   │   └── study.json
│   │
│   ├── stats/                  # 统计页（进度）
│   │   ├── stats.wxml
│   │   ├── stats.wxss
│   │   ├── stats.js
│   │   └── stats.json
│   │
│   └── complete/               # 完成页
│       ├── complete.wxml
│       ├── complete.wxss
│       ├── complete.js
│       └── complete.json
│
├── data/                       # 数据目录
│   └── words.js                # 词库数据（<2MB）
│
├── utils/                      # 工具类
│   ├── sm2.js                  # SM-2 算法
│   ├── storage.js              # 存储封装
│   └── audio.js                # 音频管理
│
├── cloudfunctions/             # 云函数（可选）
│   └── getTTS/                 # TTS 语音合成
│       └── index.js
│
├── app.js                      # 小程序入口
├── app.json                    # 全局配置
├── app.wxss                    # 全局样式
└── project.config.json         # 项目配置
```

## 关键文件示例

### 1. app.json（全局配置）
```json
{
  "pages": [
    "pages/index/index",
    "pages/study/study",
    "pages/stats/stats",
    "pages/complete/complete"
  ],
  "window": {
    "navigationBarTitleText": "每日背单词",
    "navigationBarBackgroundColor": "#667eea",
    "navigationBarTextStyle": "white",
    "backgroundColor": "#f5f5f5"
  },
  "tabBar": {
    "color": "#999",
    "selectedColor": "#667eea",
    "list": [
      {
        "pagePath": "pages/index/index",
        "text": "学习",
        "iconPath": "images/study.png",
        "selectedIconPath": "images/study-active.png"
      },
      {
        "pagePath": "pages/stats/stats",
        "text": "统计",
        "iconPath": "images/stats.png",
        "selectedIconPath": "images/stats-active.png"
      }
    ]
  },
  "cloud": true
}
```

### 2. pages/study/study.wxml
```xml
<view class="container">
  <!-- 学习卡片 -->
  <view class="card" wx:if="{{currentWord}}">
    <view class="word-display">
      <view class="word-with-audio">
        <text class="word">{{currentWord.word}}</text>
        <view class="btn-audio" bindtap="speakWord">🔊</view>
      </view>
      
      <button 
        wx:if="{{!showAnswer}}" 
        class="btn-primary" 
        bindtap="showAnswer">
        显示释义
      </button>
      
      <view wx:if="{{showAnswer}}" class="answer-section">
        <text class="phonetic">{{currentWord.phonetic}}</text>
        <text class="definition">{{currentWord.definition}}</text>
        <text class="example">{{currentWord.example}}</text>
      </view>
    </view>
    
    <!-- 反馈按钮 -->
    <view wx:if="{{showAnswer}}" class="feedback-buttons">
      <text>掌握程度：</text>
      <button class="btn btn-hard" data-quality="1" bindtap="submitFeedback">
        不认识
      </button>
      <button class="btn btn-good" data-quality="3" bindtap="submitFeedback">
        模糊
      </button>
      <button class="btn btn-easy" data-quality="5" bindtap="submitFeedback">
        熟练
      </button>
    </view>
  </view>
  
  <!-- 进度 -->
  <view class="progress">
    <text>剩余 {{remaining}} 个</text>
  </view>
</view>
```

### 3. pages/study/study.js
```javascript
const sm2 = require('../../utils/sm2.js');
const storage = require('../../utils/storage.js');
const words = require('../../data/words.js');

Page({
  data: {
    currentWord: null,
    showAnswer: false,
    remaining: 0,
    todayQueue: []
  },

  onLoad() {
    this.loadTodayQueue();
    this.showNextWord();
  },

  loadTodayQueue() {
    const progress = storage.getProgress();
    const queue = [];
    
    // 加载需复习的词
    words.forEach(word => {
      const wordProgress = progress[word.word];
      if (wordProgress && new Date(wordProgress.nextReview) <= new Date()) {
        queue.push({...word, isReview: true});
      }
    });
    
    // 加载新词（10个）
    let newCount = 0;
    words.forEach(word => {
      if (newCount >= 10) return;
      if (!progress[word.word]) {
        queue.push({...word, isReview: false});
        newCount++;
      }
    });
    
    this.setData({
      todayQueue: queue,
      remaining: queue.length
    });
  },

  showNextWord() {
    const { todayQueue } = this.data;
    
    if (todayQueue.length === 0) {
      wx.redirectTo({ url: '/pages/complete/complete' });
      return;
    }
    
    const currentWord = todayQueue[0];
    this.setData({
      currentWord,
      showAnswer: false
    });
    
    // 自动发音
    this.speakWord();
  },

  showAnswer() {
    this.setData({ showAnswer: true });
  },

  submitFeedback(e) {
    const quality = parseInt(e.currentTarget.dataset.quality);
    const { currentWord, todayQueue } = this.data;
    
    // SM-2 算法计算
    const progress = storage.getProgress();
    const wordProgress = progress[currentWord.word] || {
      repetitions: 0,
      easeFactor: 2.5,
      interval: 0
    };
    
    const result = sm2.calculate(quality, wordProgress);
    progress[currentWord.word] = result;
    storage.saveProgress(progress);
    
    // 下一个单词
    todayQueue.shift();
    this.setData({
      todayQueue,
      remaining: todayQueue.length
    });
    
    this.showNextWord();
  },

  speakWord() {
    // 方案1: 使用预录音频
    const audio = wx.createInnerAudioContext();
    audio.src = `https://your-cdn.com/audio/${this.data.currentWord.word}.mp3`;
    audio.play();
    
    // 方案2: 调用云函数TTS（示例）
    // wx.cloud.callFunction({
    //   name: 'getTTS',
    //   data: { word: this.data.currentWord.word }
    // }).then(res => {
    //   const audio = wx.createInnerAudioContext();
    //   audio.src = res.result.audioUrl;
    //   audio.play();
    // });
  }
});
```

### 4. utils/sm2.js（算法迁移）
```javascript
// 直接复制 Web 版的 SM2Algorithm 类
class SM2Algorithm {
  static calculate(quality, wordProgress) {
    const { repetitions, easeFactor, interval } = wordProgress;
    
    let newEaseFactor = easeFactor + (0.1 - (5 - quality) * (0.08 + (5 - quality) * 0.02));
    if (newEaseFactor < 1.3) newEaseFactor = 1.3;
    
    let newRepetitions = repetitions;
    let newInterval = interval;
    
    if (quality < 3) {
      newRepetitions = 0;
      newInterval = 1;
    } else {
      newRepetitions += 1;
      if (newRepetitions === 1) {
        newInterval = 1;
      } else if (newRepetitions === 2) {
        newInterval = 6;
      } else {
        newInterval = Math.round(interval * newEaseFactor);
      }
    }
    
    const nextReview = new Date();
    nextReview.setDate(nextReview.getDate() + newInterval);
    
    return {
      repetitions: newRepetitions,
      easeFactor: newEaseFactor,
      interval: newInterval,
      nextReview: nextReview.toISOString(),
      lastReview: new Date().toISOString()
    };
  }
}

module.exports = SM2Algorithm;
```

### 5. utils/storage.js（存储封装）
```javascript
module.exports = {
  getProgress() {
    return wx.getStorageSync('vocabulary-progress') || {};
  },
  
  saveProgress(data) {
    wx.setStorageSync('vocabulary-progress', data);
  },
  
  clearProgress() {
    wx.removeStorageSync('vocabulary-progress');
  }
};
```

## 发音方案详解

### 方案A: 预录音频（最稳定）

1. **生成音频文件**
```python
# generate_audio.py
import requests
import json

def generate_audio_files():
    with open('words-cet4-full.json', 'r', encoding='utf-8') as f:
        words = json.load(f)
    
    for word_data in words:
        word = word_data['word']
        # 调用有道 TTS API
        audio_url = f"https://dict.youdao.com/dictvoice?audio={word}&type=1"
        
        response = requests.get(audio_url)
        with open(f'audio/{word}.mp3', 'wb') as f:
            f.write(response.content)
        
        print(f"Generated: {word}.mp3")

generate_audio_files()
```

2. **上传到腾讯云 COS**
```javascript
// 小程序中引用
const audioUrl = `https://your-cdn.com/audio/${word}.mp3`;
```

### 方案B: 云函数实时 TTS

```javascript
// cloudfunctions/getTTS/index.js
const cloud = require('wx-server-sdk');
const request = require('request');

cloud.init();

exports.main = async (event) => {
  const { word } = event;
  
  // 调用百度 TTS API（示例）
  const audioUrl = await getBaiduTTS(word);
  
  return { audioUrl };
};

async function getBaiduTTS(text) {
  // 实现百度 TTS API 调用
  // ...
  return 'https://audio-url.mp3';
}
```

## 部署清单

1. **注册小程序账号** - 微信公众平台
2. **安装开发工具** - 微信开发者工具
3. **开通云开发**（可选） - 用于云存储和云函数
4. **准备音频资源** - 预生成或实时TTS
5. **转换代码** - 按上述结构改造
6. **测试发布** - 提交审核

## 工作量估算

- **代码转换**: 2-3 天
- **音频准备**: 1-2 天（预录方案）
- **测试调试**: 1-2 天
- **审核上线**: 1-7 天

**总计**: 约 1-2 周

## 优势对比

| 特性 | Web 版 | 小程序版 |
|------|--------|----------|
| 分享传播 | ⭐⭐ | ⭐⭐⭐⭐⭐ |
| 消息推送 | ❌ | ✅ 模板消息 |
| 离线使用 | ⭐⭐ | ⭐⭐⭐⭐ |
| 安装门槛 | 无 | 无 |
| 开发成本 | 低 | 中 |
| 运营成本 | 低 | 中（云服务）|

需要我帮你生成完整的小程序项目模板吗？
