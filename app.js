// 配置
const VOCAB_URL = 'words-cet46.json';
const STORAGE_KEY = 'vocabulary-progress';
const NEW_WORDS_PER_DAY = 10;
const DAY_MS = 24 * 60 * 60 * 1000;

// 词库数据（从外部 JSON 加载后填充）
let wordDatabase = [];

// 语音合成工具
class SpeechHelper {
    constructor() {
        this.synth = window.speechSynthesis;
        this.voice = null;
        this.initVoice();
    }

    initVoice() {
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
    /**
     * @param {number} quality 0-5，0最差，5最好
     * @param {{repetitions:number, easeFactor:number, interval:number}} prev
     * @returns {{repetitions:number, easeFactor:number, interval:number, nextReview:string, lastReview:string}}
     */
    static calculateNextReview(quality, prev) {
        const { repetitions, easeFactor, interval } = prev;

        let newEaseFactor = easeFactor + (0.1 - (5 - quality) * (0.08 + (5 - quality) * 0.02));
        if (newEaseFactor < 1.3) newEaseFactor = 1.3;

        let newRepetitions;
        let newInterval;

        if (quality < 3) {
            // 回答错误，重置
            newRepetitions = 0;
            newInterval = 1;
        } else {
            newRepetitions = repetitions + 1;
            if (newRepetitions === 1) {
                newInterval = 1;
            } else if (newRepetitions === 2) {
                newInterval = 6;
            } else {
                newInterval = Math.round(interval * newEaseFactor);
            }
        }

        const now = new Date();
        return {
            repetitions: newRepetitions,
            easeFactor: newEaseFactor,
            interval: newInterval,
            lastReview: now.toISOString(),
            nextReview: new Date(now.getTime() + newInterval * DAY_MS).toISOString(),
        };
    }
}

// 应用状态管理
class VocabularyApp {
    constructor() {
        this.progress = this.loadProgress();
        this.todayQueue = [];
        this.currentWordIndex = 0;
        this.todayLearned = 0;
    }

    loadProgress() {
        const saved = localStorage.getItem(STORAGE_KEY);
        return saved ? JSON.parse(saved) : {};
    }

    saveProgress() {
        localStorage.setItem(STORAGE_KEY, JSON.stringify(this.progress));
    }

    /** 重新开始一轮学习：组装今日队列、重置计数。返回队列长度。 */
    startNewSession() {
        this.todayQueue = this.buildTodayQueue();
        this.currentWordIndex = 0;
        this.todayLearned = 0;
        return this.todayQueue.length;
    }

    buildTodayQueue() {
        const now = new Date();
        const queue = [];

        // 1. 到期需要复习的单词
        for (const wordData of wordDatabase) {
            const p = this.progress[wordData.word];
            if (p && p.nextReview && new Date(p.nextReview) <= now) {
                queue.push({ ...wordData, isReview: true });
            }
        }

        // 2. 新单词（每日上限）
        let newCount = 0;
        for (const wordData of wordDatabase) {
            if (newCount >= NEW_WORDS_PER_DAY) break;
            if (!this.progress[wordData.word]) {
                queue.push({ ...wordData, isReview: false });
                newCount++;
            }
        }

        // 打乱顺序
        return queue.sort(() => Math.random() - 0.5);
    }

    getCurrentWord() {
        return this.todayQueue[this.currentWordIndex];
    }

    submitFeedback(quality) {
        const currentWord = this.getCurrentWord();
        if (!currentWord) return;

        const prev = this.progress[currentWord.word] || {
            repetitions: 0,
            easeFactor: 2.5,
            interval: 0,
        };

        this.progress[currentWord.word] = SM2Algorithm.calculateNextReview(quality, prev);

        this.saveProgress();
        this.todayLearned++;
        this.currentWordIndex++;
    }

    isComplete() {
        return this.currentWordIndex >= this.todayQueue.length;
    }

    getStats() {
        return {
            todayLearned: this.todayLearned,
            totalLearned: Object.keys(this.progress).length,
            remaining: Math.max(0, this.todayQueue.length - this.currentWordIndex),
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
                const quality = parseInt(e.target.dataset.quality, 10);
                this.submitFeedback(quality);
            });
        });
    }

    speakCurrentWord() {
        const word = this.app.getCurrentWord();
        if (word) this.speech.speak(word.word);
    }

    startStudy() {
        const queueLength = this.app.startNewSession();
        if (queueLength === 0) {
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
        this.phoneticEl.textContent = word.phonetic || '';
        this.phoneticEl.classList.toggle('hidden', !word.phonetic);
        this.definitionEl.textContent = word.definition || '';
        this.exampleEl.textContent = word.example || '';
        this.exampleEl.classList.toggle('hidden', !word.example);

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
        const response = await fetch(VOCAB_URL);
        if (!response.ok) throw new Error(`HTTP ${response.status}`);
        wordDatabase = await response.json();
        console.log(`Loaded ${wordDatabase.length} words`);
    } catch (error) {
        console.error('Failed to load vocabulary:', error);
        alert(`词库加载失败，请检查 ${VOCAB_URL} 文件是否存在`);
    }
}

// 初始化应用
document.addEventListener('DOMContentLoaded', async () => {
    await loadWordDatabase();
    const app = new VocabularyApp();
    new UIController(app);
});
