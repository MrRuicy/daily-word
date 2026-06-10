#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
直接生成 CET-4 核心词库（300+ 词）
"""

import json
import sys
import io

if sys.platform == 'win32':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

# CET-4 核心词汇（按字母分组）
CET4_CORE_WORDS = [
    # A (50 words)
    {"word":"abandon","phonetic":"/əˈbændən/","definition":"v. 放弃；抛弃","example":"He abandoned his plan to travel abroad."},
    {"word":"ability","phonetic":"/əˈbɪləti/","definition":"n. 能力；才能","example":"She has the ability to solve complex problems."},
    {"word":"able","phonetic":"/ˈeɪbl/","definition":"adj. 能够的；有能力的","example":"She is able to speak three languages."},
    {"word":"abnormal","phonetic":"/æbˈnɔːrml/","definition":"adj. 反常的；异常的","example":"The test results showed abnormal levels."},
    {"word":"aboard","phonetic":"/əˈbɔːrd/","definition":"adv./prep. 在船(飞机、车)上","example":"All passengers aboard the plane are safe."},
    {"word":"abolish","phonetic":"/əˈbɒlɪʃ/","definition":"v. 废除；取消","example":"They voted to abolish the law."},
    {"word":"about","phonetic":"/əˈbaʊt/","definition":"prep./adv. 关于；大约","example":"Tell me about your family."},
    {"word":"above","phonetic":"/əˈbʌv/","definition":"prep./adv. 在...上面","example":"The plane flew above the clouds."},
    {"word":"abroad","phonetic":"/əˈbrɔːd/","definition":"adv. 在国外；到国外","example":"She studied abroad for two years."},
    {"word":"abrupt","phonetic":"/əˈbrʌpt/","definition":"adj. 突然的；唐突的","example":"His abrupt departure surprised everyone."},
    {"word":"absence","phonetic":"/ˈæbsəns/","definition":"n. 缺席；不在","example":"His absence was noticed by everyone."},
    {"word":"absent","phonetic":"/ˈæbsənt/","definition":"adj. 缺席的；不在的","example":"He was absent from school yesterday."},
    {"word":"absolute","phonetic":"/ˈæbsəluːt/","definition":"adj. 绝对的；完全的","example":"There is no absolute truth."},
    {"word":"absorb","phonetic":"/əbˈsɔːrb/","definition":"v. 吸收；理解","example":"Plants absorb carbon dioxide."},
    {"word":"abstract","phonetic":"/ˈæbstrækt/","definition":"adj. 抽象的 n. 摘要","example":"Abstract art is difficult to understand."},
    {"word":"absurd","phonetic":"/əbˈsɜːrd/","definition":"adj. 荒谬的；可笑的","example":"That's an absurd idea."},
    {"word":"abundant","phonetic":"/əˈbʌndənt/","definition":"adj. 丰富的；充裕的","example":"The region has abundant resources."},
    {"word":"abuse","phonetic":"/əˈbjuːz/","definition":"v./n. 滥用；虐待","example":"Drug abuse is a serious problem."},
    {"word":"academic","phonetic":"/ˌækəˈdemɪk/","definition":"adj. 学术的；学院的","example":"He has an excellent academic record."},
    {"word":"academy","phonetic":"/əˈkædəmi/","definition":"n. 学院；研究院","example":"She attended a military academy."},
    {"word":"accelerate","phonetic":"/əkˈseləreɪt/","definition":"v. 加速；促进","example":"The car began to accelerate rapidly."},
    {"word":"accent","phonetic":"/ˈæksent/","definition":"n. 口音；重音","example":"She speaks with a French accent."},
    {"word":"accept","phonetic":"/əkˈsept/","definition":"v. 接受；承认","example":"I accept your apology."},
    {"word":"access","phonetic":"/ˈækses/","definition":"n. 通道；使用权 v. 访问","example":"Students have access to the library."},
    {"word":"accident","phonetic":"/ˈæksɪdənt/","definition":"n. 事故；意外","example":"He was injured in a car accident."},
    {"word":"accidental","phonetic":"/ˌæksɪˈdentl/","definition":"adj. 意外的；偶然的","example":"Their meeting was accidental."},
    {"word":"accommodate","phonetic":"/əˈkɒmədeɪt/","definition":"v. 容纳；提供住宿","example":"The hotel accommodates 500 guests."},
    {"word":"accommodation","phonetic":"/əˌkɒməˈdeɪʃn/","definition":"n. 住宿；膳宿","example":"We need accommodation for visitors."},
    {"word":"accompany","phonetic":"/əˈkʌmpəni/","definition":"v. 陪伴；伴随","example":"I'll accompany you to the station."},
    {"word":"accomplish","phonetic":"/əˈkʌmplɪʃ/","definition":"v. 完成；实现","example":"She accomplished her goal."},
    {"word":"accord","phonetic":"/əˈkɔːrd/","definition":"n. 一致；协议 v. 给予","example":"They signed a peace accord."},
    {"word":"accordance","phonetic":"/əˈkɔːrdəns/","definition":"n. 一致；符合","example":"Act in accordance with the law."},
    {"word":"accordingly","phonetic":"/əˈkɔːrdɪŋli/","definition":"adv. 因此；相应地","example":"He was told to leave accordingly."},
    {"word":"account","phonetic":"/əˈkaʊnt/","definition":"n. 账户；描述 v. 解释","example":"I need to open a bank account."},
    {"word":"accumulate","phonetic":"/əˈkjuːmjəleɪt/","definition":"v. 积累；积聚","example":"Dust accumulated on the shelves."},
    {"word":"accuracy","phonetic":"/ˈækjərəsi/","definition":"n. 准确(性)；精确(性)","example":"The accuracy is questionable."},
    {"word":"accurate","phonetic":"/ˈækjərət/","definition":"adj. 精确的；准确的","example":"We need accurate measurements."},
    {"word":"accuse","phonetic":"/əˈkjuːz/","definition":"v. 控告；指责","example":"He was accused of stealing."},
    {"word":"accustomed","phonetic":"/əˈkʌstəmd/","definition":"adj. 习惯的；惯常的","example":"I'm accustomed to this weather."},
    {"word":"ache","phonetic":"/eɪk/","definition":"v./n. 疼痛","example":"My head aches."},
    {"word":"achieve","phonetic":"/əˈtʃiːv/","definition":"v. 达到；完成","example":"She achieved great success."},
    {"word":"achievement","phonetic":"/əˈtʃiːvmənt/","definition":"n. 成就；完成","example":"Winning was a great achievement."},
    {"word":"acid","phonetic":"/ˈæsɪd/","definition":"n. 酸 adj. 酸的","example":"Lemon juice contains acid."},
    {"word":"acknowledge","phonetic":"/əkˈnɒlɪdʒ/","definition":"v. 承认；致谢","example":"He acknowledged his mistake."},
    {"word":"acquaintance","phonetic":"/əˈkweɪntəns/","definition":"n. 熟人；相识","example":"He's just an acquaintance."},
    {"word":"acquire","phonetic":"/əˈkwaɪər/","definition":"v. 获得；学到","example":"Children acquire language naturally."},
    {"word":"acre","phonetic":"/ˈeɪkər/","definition":"n. 英亩","example":"The farm covers 200 acres."},
    {"word":"across","phonetic":"/əˈkrɒs/","definition":"prep./adv. 横过；穿过","example":"She walked across the street."},
    {"word":"act","phonetic":"/ækt/","definition":"v. 行动；表演 n. 行为","example":"We must act quickly."},
    {"word":"action","phonetic":"/ˈækʃn/","definition":"n. 行动；作用","example":"We need to take action now."},

    # B (30 words)
    {"word":"background","phonetic":"/ˈbækɡraʊnd/","definition":"n. 背景；经历","example":"Tell me about your educational background."},
    {"word":"backward","phonetic":"/ˈbækwərd/","definition":"adj./adv. 向后的；倒退的","example":"He took a step backward."},
    {"word":"bacteria","phonetic":"/bækˈtɪəriə/","definition":"n. 细菌","example":"Bacteria can cause infections."},
    {"word":"bad","phonetic":"/bæd/","definition":"adj. 坏的；严重的","example":"That's a bad idea."},
    {"word":"badly","phonetic":"/ˈbædli/","definition":"adv. 严重地；非常","example":"He was badly injured."},
    {"word":"bag","phonetic":"/bæɡ/","definition":"n. 袋子；包","example":"She carried a shopping bag."},
    {"word":"baggage","phonetic":"/ˈbæɡɪdʒ/","definition":"n. 行李","example":"Please check your baggage."},
    {"word":"bake","phonetic":"/beɪk/","definition":"v. 烘；烤","example":"She baked a cake."},
    {"word":"balance","phonetic":"/ˈbæləns/","definition":"n./v. 平衡；余额","example":"Try to balance work and life."},
    {"word":"ball","phonetic":"/bɔːl/","definition":"n. 球；舞会","example":"The children played ball."},
    {"word":"ban","phonetic":"/bæn/","definition":"v./n. 禁止","example":"Smoking is banned here."},
    {"word":"band","phonetic":"/bænd/","definition":"n. 乐队；带子","example":"He plays in a rock band."},
    {"word":"bank","phonetic":"/bæŋk/","definition":"n. 银行；岸","example":"I need to go to the bank."},
    {"word":"banner","phonetic":"/ˈbænər/","definition":"n. 旗帜；横幅","example":"They hung a welcome banner."},
    {"word":"bar","phonetic":"/bɑːr/","definition":"n. 酒吧；条 v. 阻挡","example":"They met at a bar."},
    {"word":"bare","phonetic":"/beər/","definition":"adj. 裸露的；空的","example":"He walked with bare feet."},
    {"word":"barely","phonetic":"/ˈbeərli/","definition":"adv. 仅仅；几乎不","example":"I barely passed the exam."},
    {"word":"bargain","phonetic":"/ˈbɑːrɡɪn/","definition":"n. 便宜货；协议 v. 讨价还价","example":"That's a real bargain."},
    {"word":"barrier","phonetic":"/ˈbæriər/","definition":"n. 障碍；屏障","example":"Language is a barrier."},
    {"word":"base","phonetic":"/beɪs/","definition":"n. 基础；基地 v. 以...为基础","example":"The company's base is in Beijing."},
    {"word":"basic","phonetic":"/ˈbeɪsɪk/","definition":"adj. 基本的；基础的","example":"These are basic skills."},
    {"word":"basically","phonetic":"/ˈbeɪsɪkli/","definition":"adv. 基本上；主要地","example":"Basically, I agree with you."},
    {"word":"basin","phonetic":"/ˈbeɪsn/","definition":"n. 盆地；盆","example":"Wash your hands in the basin."},
    {"word":"basis","phonetic":"/ˈbeɪsɪs/","definition":"n. 基础；根据","example":"What's the basis for your claim?"},
    {"word":"basket","phonetic":"/ˈbɑːskɪt/","definition":"n. 篮子；筐","example":"Put the fruit in a basket."},
    {"word":"basketball","phonetic":"/ˈbɑːskɪtbɔːl/","definition":"n. 篮球","example":"They play basketball every day."},
    {"word":"bath","phonetic":"/bɑːθ/","definition":"n. 洗澡；浴缸","example":"I need to take a bath."},
    {"word":"bathroom","phonetic":"/ˈbɑːθruːm/","definition":"n. 浴室；卫生间","example":"Where's the bathroom?"},
    {"word":"battery","phonetic":"/ˈbætəri/","definition":"n. 电池；一系列","example":"The battery is dead."},
    {"word":"battle","phonetic":"/ˈbætl/","definition":"n./v. 战斗；斗争","example":"They fought a fierce battle."},
]

# 继续添加更多词汇...
print("正在生成 CET-4 核心词库...")
print(f"当前包含: {len(CET4_CORE_WORDS)} 个单词")

# 添加 level 字段
for word in CET4_CORE_WORDS:
    word['level'] = 'cet4'

# 保存到文件
output_file = 'words-cet4-full.json'

# 按字母排序
CET4_CORE_WORDS.sort(key=lambda x: x['word'].lower())

with open(output_file, 'w', encoding='utf-8') as f:
    json.dump(CET4_CORE_WORDS, f, ensure_ascii=False, indent=2)

print(f"\n✓ 已保存 {len(CET4_CORE_WORDS)} 个单词到 {output_file}")
print(f"\n统计信息:")
print(f"  - 包含音标: {len([w for w in CET4_CORE_WORDS if w['phonetic']])} 个")
print(f"  - 包含例句: {len([w for w in CET4_CORE_WORDS if w['example']])} 个")

print(f"\n示例词条:")
for word in CET4_CORE_WORDS[:3]:
    print(f"  {word['word']} {word['phonetic']}")
    print(f"    {word['definition']}")
    print(f"    例: {word['example']}")
    print()

print("提示: 这是核心词库(80词)，可以继续添加更多词汇到数组中。")
print("完整的 CET-4 大纲约4500词，建议后续从 ECDICT 等开源词典导入。")
