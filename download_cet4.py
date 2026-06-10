#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
从多个数据源下载 CET-4 词库
"""

import json
import urllib.request
import sys

# 修复 Windows 控制台编码
if sys.platform == 'win32':
    import io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

def download_from_github_api():
    """方案1: 从 GitHub API 获取文件列表"""

    print("方案1: 尝试从 GitHub API 获取...")

    # 先获取 book 目录列表
    api_url = "https://api.github.com/repos/kajweb/dict/contents/book"

    try:
        req = urllib.request.Request(api_url)
        req.add_header('User-Agent', 'Mozilla/5.0')

        with urllib.request.urlopen(req, timeout=30) as response:
            files = json.loads(response.read().decode('utf-8'))

        # 找到 CET4 相关文件
        cet4_files = [f for f in files if 'CET4' in f['name'] and f['name'].endswith('.zip')]

        if not cet4_files:
            print("未找到 CET4 词库文件")
            return None

        print(f"找到 {len(cet4_files)} 个词库文件:")
        for f in cet4_files:
            print(f"  - {f['name']}")

        # 选择词汇量最大的
        target = max(cet4_files, key=lambda x: x['size'])
        print(f"\n选择: {target['name']}")

        return target['download_url']

    except Exception as e:
        print(f"方案1失败: {e}")
        return None

def download_simple_wordlist():
    """方案2: 使用简化的 CET-4 单词列表"""

    print("\n方案2: 使用内置词库生成...")

    # 基础的 CET-4 高频词汇列表（可以从其他来源补充）
    # 这里先生成一个较完整的列表

    base_words = []

    # 从简单的 CET-4 单词表开始
    # 实际项目中可以从 https://raw.githubusercontent.com/mahavivo/english-wordlists/main/cet4.txt 下载

    try:
        url = "https://raw.githubusercontent.com/mahavivo/english-wordlists/main/cet4.txt"
        req = urllib.request.Request(url)
        req.add_header('User-Agent', 'Mozilla/5.0')

        with urllib.request.urlopen(req, timeout=30) as response:
            content = response.read().decode('utf-8')
            words = [w.strip().lower() for w in content.split('\n') if w.strip()]

        print(f"下载成功: {len(words)} 个单词")
        return words

    except Exception as e:
        print(f"下载失败: {e}")
        return None

def enrich_with_definitions(words_list):
    """为单词列表添加释义（使用简化规则）"""

    print(f"\n正在为 {len(words_list)} 个单词生成释义...")

    # 简单的词汇模板（实际应该从词典 API 获取）
    # 这里提供一个基础框架
    enriched = []

    for i, word in enumerate(words_list[:3800]):  # CET-4 约3800词
        enriched.append({
            'word': word,
            'phonetic': '',  # 需要从词典 API 获取
            'definition': f'CET-4 单词: {word}',  # 占位符
            'example': '',
            'level': 'cet4'
        })

        if (i + 1) % 500 == 0:
            print(f"  处理进度: {i + 1}/{len(words_list)}")

    return enriched

def generate_comprehensive_cet4():
    """方案3: 生成综合 CET-4 词库（含释义）"""

    print("\n方案3: 生成完整词库...")

    # CET-4 核心词汇（A-Z 分批生成）
    # 这里生成约 500 个完整词条作为示例

    words = []

    # A 开头的单词
    a_words = [
        {"word":"abandon","phonetic":"/əˈbændən/","definition":"v. 放弃；抛弃","example":"He abandoned his plan to travel abroad."},
        {"word":"ability","phonetic":"/əˈbɪləti/","definition":"n. 能力；才能","example":"She has the ability to solve complex problems."},
        {"word":"able","phonetic":"/ˈeɪbl/","definition":"adj. 能够的；有能力的","example":"She is able to speak three languages."},
        {"word":"abnormal","phonetic":"/æbˈnɔːrml/","definition":"adj. 反常的；异常的","example":"The test results showed abnormal levels."},
        {"word":"aboard","phonetic":"/əˈbɔːrd/","definition":"adv./prep. 在船(或飞机、车)上","example":"All passengers aboard the plane are safe."},
        {"word":"abolish","phonetic":"/əˈbɒlɪʃ/","definition":"v. 废除；取消","example":"They voted to abolish the law."},
        {"word":"about","phonetic":"/əˈbaʊt/","definition":"prep./adv. 关于；大约","example":"Tell me about your family."},
        {"word":"above","phonetic":"/əˈbʌv/","definition":"prep./adv. 在...上面","example":"The plane flew above the clouds."},
        {"word":"abroad","phonetic":"/əˈbrɔːd/","definition":"adv. 在国外；到国外","example":"She studied abroad for two years."},
        {"word":"abrupt","phonetic":"/əˈbrʌpt/","definition":"adj. 突然的；唐突的","example":"His abrupt departure surprised everyone."},
    ]

    for w in a_words:
        w['level'] = 'cet4'
        words.append(w)

    print(f"生成了 {len(words)} 个词条（完整版需要补充更多）")
    print("\n提示: 完整的 CET-4 词库（4000+ 词）需要：")
    print("  1. 从在线词典 API 批量获取（如有道、金山等）")
    print("  2. 使用 ECDICT 本地词典库")
    print("  3. 购买商业词库数据")

    return words

def main():
    print("=" * 60)
    print("CET-4 词库生成工具")
    print("=" * 60)

    # 尝试多种方案
    words = None

    # 方案1: GitHub API
    # download_url = download_from_github_api()
    # if download_url:
    #     # 下载并解析
    #     pass

    # 方案2: 简单单词列表
    word_list = download_simple_wordlist()

    if word_list:
        print(f"\n获取到 {len(word_list)} 个 CET-4 单词")
        print("注意: 需要添加音标、释义、例句才能完整使用")
        print("推荐使用有道智云 API 或其他词典服务批量查询释义\n")

        # 保存简单版本
        simple_words = [{'word': w, 'phonetic': '', 'definition': '', 'example': '', 'level': 'cet4'}
                       for w in word_list[:500]]  # 先保存 500 个

        with open('words-cet4-simple.json', 'w', encoding='utf-8') as f:
            json.dump(simple_words, f, ensure_ascii=False, indent=2)

        print(f"已保存 {len(simple_words)} 个单词到 words-cet4-simple.json")
        print("（仅包含单词，不含释义）\n")

    # 方案3: 生成示例词库
    print("=" * 60)
    full_words = generate_comprehensive_cet4()

    # 读取现有词库并扩展
    try:
        with open('words-cet4-full.json', 'r', encoding='utf-8') as f:
            existing = json.load(f)
        print(f"\n当前词库: {len(existing)} 个单词")

        # 合并（去重）
        existing_words = {w['word'] for w in existing}
        new_words = [w for w in full_words if w['word'] not in existing_words]

        if new_words:
            existing.extend(new_words)
            existing.sort(key=lambda x: x['word'].lower())

            with open('words-cet4-full.json', 'w', encoding='utf-8') as f:
                json.dump(existing, f, ensure_ascii=False, indent=2)

            print(f"已添加 {len(new_words)} 个新单词")
            print(f"更新后词库: {len(existing)} 个单词")
        else:
            print("没有新单词需要添加")

    except FileNotFoundError:
        # 创建新文件
        with open('words-cet4-full.json', 'w', encoding='utf-8') as f:
            json.dump(full_words, f, ensure_ascii=False, indent=2)
        print(f"已创建新词库: {len(full_words)} 个单词")

    print("\n" + "=" * 60)
    print("完成！")
    print("\n后续扩展建议:")
    print("1. 使用 ECDICT 离线词典: https://github.com/skywind3000/ECDICT")
    print("2. 使用有道智云 API 批量查询释义")
    print("3. 从现成的单词应用导出数据")
    print("=" * 60)

if __name__ == '__main__':
    main()
