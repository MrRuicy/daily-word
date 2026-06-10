// 词库数据（从外部 JSON 加载）
let WORD_DATABASE = [];

// 语音合成工具
class SpeechHelper {
    constructor() {
        this.synth = window.speechSynthesis;
        this.voice = null;
        this.initVoice();
    }

    initVoice() {
        // 等待语音列表加载
        const setVoice = () => {
            const voices = this.synth.getVoices();
            // 优先选择英文语音（美式或英式）
            this.voice = voices.find(v => v.lang.startsWith('en-US')) ||
                        voices.find(v => v.lang.startsWith('en-GB')) ||
                        voices.find(v => v.lang.startsWith('en'));
        };

        setVoice();
        // 某些浏览器需要异步加载语音列表
        if (this.synth.onvoiceschanged !== undefined) {
            this.synth.onvoiceschanged = setVoice;
        }
    }

    speak(text, rate = 0.9) {
        // 停止当前播放
        this.synth.cancel();

        const utterance = new SpeechSynthesisUtterance(text);
        utterance.rate = rate; // 语速稍慢，便于听清
        utterance.pitch = 1;
        utterance.volume = 1;

        if (this.voice) {
            utterance.voice = this.voice;
        }

        this.synth.speak(utterance);
    }

    stop() {
        this.synth.cancel();
    }
}

// SM-2 算法实现
class SM2Algorithm {
    static calculateNextReview(quality, repetitions, easeFactor, interval) {
        // quality: 0-5，0最差，5最好
        // repetitions: 连续正确次数
        // easeFactor: 难度系数（初始2.5）
        // interval: 当前间隔天数

        let newEaseFactor = easeFactor + (0.1 - (5 - quality) * (0.08 + (5 - quality) * 0.02));
        if (newEaseFactor < 1.3) newEaseFactor = 1.3;

        let newRepetitions = repetitions;
        let newInterval = interval;

        if (quality < 3) {
            // 回答错误，重置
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

        return {
            repetitions: newRepetitions,
            easeFactor: newEaseFactor,
            interval: newInterval,
            nextReview: new Date(Date.now() + newInterval * 24 * 60 * 60 * 1000)
        };
    }
}

// 应用状态管理
class VocabularyApp {
    constructor() {
        this.loadProgress();
        this.todayQueue = [];
        this.currentWordIndex = 0;
        this.todayLearned = 0;
        this.NEW_WORDS_PER_DAY = 10;
    }

    loadProgress() {
        const saved = localStorage.getItem('vocabulary-progress');
        this.progress = saved ? JSON.parse(saved) : {};
    }

    saveProgress() {
        localStorage.setItem('vocabulary-progress', JSON.stringify(this.progress));
    }

    getTodayQueue() {
        const today = new Date().toDateString();
        const queue = [];

        // 1. 加载需要复习的单词
        WORD_DATABASE.forEach((wordData, index) => {
            const progress = this.progress[wordData.word];
            if (progress && progress.nextReview) {
                const nextReviewDate = new Date(progress.nextReview);
                if (nextReviewDate <= new Date()) {
                    queue.push({ ...wordData, index, isReview: true });
                }
            }
        });

        // 2. 加载新单词
        let newWordsCount = 0;
        WORD_DATABASE.forEach((wordData, index) => {
            if (newWordsCount >= this.NEW_WORDS_PER_DAY) return;
            if (!this.progress[wordData.word]) {
                queue.push({ ...wordData, index, isReview: false });
                newWordsCount++;
            }
        });

        // 打乱顺序
        return queue.sort(() => Math.random() - 0.5);
    }

    getCurrentWord() {
        return this.todayQueue[this.currentWordIndex];
    }

    submitFeedback(quality) {
        const currentWord = this.getCurrentWord();
        if (!currentWord) return;

        const wordProgress = this.progress[currentWord.word] || {
            repetitions: 0,
            easeFactor: 2.5,
            interval: 0
        };

        const result = SM2Algorithm.calculateNextReview(
            quality,
            wordProgress.repetitions,
            wordProgress.easeFactor,
            wordProgress.interval
        );

        this.progress[currentWord.word] = {
            ...result,
            lastReview: new Date(),
            nextReview: result.nextReview.toISOString()
        };

        this.saveProgress();
        this.todayLearned++;
        this.currentWordIndex++;
    }

    isComplete() {
        return this.currentWordIndex >= this.todayQueue.length;
    }

    getStats() {
        const totalLearned = Object.keys(this.progress).length;
        return {
            todayLearned: this.todayLearned,
            totalLearned: totalLearned,
            remaining: Math.max(0, this.todayQueue.length - this.currentWordIndex)
        };
    }
}

// UI 控制器
class UIController {
    constructor(app) {
        this.app = app;
        this.speech = new SpeechHelper();
        this.initElements();
        this.bindEvents();
        this.updateStats();
    }

    initElements() {
        this.welcomeMode = document.getElementById('welcome-mode');
        this.studyMode = document.getElementById('study-mode');
        this.completeMode = document.getElementById('complete-mode');

        this.wordEl = document.getElementById('word');
        this.phoneticEl = document.getElementById('phonetic');
        this.definitionEl = document.getElementById('definition');
        this.exampleEl = document.getElementById('example');

        this.showAnswerBtn = document.getElementById('show-answer');
        this.speakBtn = document.getElementById('speak-btn');
        this.answerSection = document.getElementById('answer-section');
        this.feedbackButtons = document.getElementById('feedback-buttons');

        this.todayCountEl = document.getElementById('today-count');
        this.totalCountEl = document.getElementById('total-count');
        this.progressTextEl = document.getElementById('progress-text');
        this.learnedCountEl = document.getElementById('learned-count');
    }

    bindEvents() {
        document.getElementById('start-btn').addEventListener('click', () => this.startStudy());
        document.getElementById('continue-btn').addEventListener('click', () => this.startStudy());
        this.showAnswerBtn.addEventListener('click', () => this.showAnswer());
        this.speakBtn.addEventListener('click', () => this.speakCurrentWord());

        document.querySelectorAll('#feedback-buttons .btn').forEach(btn => {
            btn.addEventListener('click', (e) => {
                const quality = parseInt(e.target.dataset.quality);
                this.submitFeedback(quality);
            });
        });
    }

    speakCurrentWord() {
        const word = this.app.getCurrentWord();
        if (word) this.speech.speak(word.word);
    }

    startStudy() {
        this.app.todayQueue = this.app.getTodayQueue();
        this.app.currentWordIndex = 0;
        this.app.todayLearned = 0;

        if (this.app.todayQueue.length === 0) {
            alert('今天没有需要学习的单词！');
            return;
        }

        this.welcomeMode.classList.add('hidden');
        this.completeMode.classList.add('hidden');
        this.studyMode.classList.remove('hidden');

        this.showNextWord();
    }

    showNextWord() {
        if (this.app.isComplete()) {
            this.showComplete();
            return;
        }

        const word = this.app.getCurrentWord();
        this.wordEl.textContent = word.word;
        this.phoneticEl.textContent = word.phonetic;
        this.definitionEl.textContent = word.definition;
        this.exampleEl.textContent = word.example;

        this.answerSection.classList.add('hidden');
        this.feedbackButtons.classList.add('hidden');
        this.showAnswerBtn.classList.remove('hidden');

        // 自动朗读单词
        setTimeout(() => this.speech.speak(word.word), 300);

        this.updateStats();
    }

    showAnswer() {
        this.answerSection.classList.remove('hidden');
        this.feedbackButtons.classList.remove('hidden');
        this.showAnswerBtn.classList.add('hidden');
    }

    submitFeedback(quality) {
        this.app.submitFeedback(quality);
        this.showNextWord();
    }

    showComplete() {
        this.studyMode.classList.add('hidden');
        this.completeMode.classList.remove('hidden');
        this.learnedCountEl.textContent = this.app.todayLearned;
        this.updateStats();
    }

    updateStats() {
        const stats = this.app.getStats();
        this.todayCountEl.textContent = stats.todayLearned;
        this.totalCountEl.textContent = stats.totalLearned;
        this.progressTextEl.textContent = `剩余 ${stats.remaining} 个`;
    }
}

// 加载词库
async function loadWordDatabase() {
    try {
        const response = await fetch('words-cet4-full.json');
        if (!response.ok) throw new Error('Failed to load vocabulary');
        WORD_DATABASE = await response.json();
        console.log(`Loaded ${WORD_DATABASE.length} words`);
    } catch (error) {
        console.error('Failed to load vocabulary:', error);
        alert('词库加载失败，请检查 words-cet4-full.json 文件是否存在');
    }
}

// 初始化应用
document.addEventListener('DOMContentLoaded', async () => {
    await loadWordDatabase();
    const app = new VocabularyApp();
    const ui = new UIController(app);
});
