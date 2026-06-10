#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
生成四六级词库 JSON 文件
数据来源：CET-4/6 大纲词汇表
"""

import json

# 四级高频词汇（按字母顺序，含音标、释义、例句）
CET4_WORDS = [
    {"word":"abandon","phonetic":"/əˈbændən/","definition":"v. 放弃；抛弃","example":"He abandoned his plan to travel abroad.","level":"cet4"},
    {"word":"ability","phonetic":"/əˈbɪləti/","definition":"n. 能力；才能","example":"She has the ability to solve complex problems.","level":"cet4"},
    {"word":"able","phonetic":"/ˈeɪbl/","definition":"adj. 能够的；有能力的","example":"She is able to speak three languages.","level":"cet4"},
    {"word":"abnormal","phonetic":"/æbˈnɔːrml/","definition":"adj. 反常的；异常的","example":"The test results showed abnormal levels.","level":"cet4"},
    {"word":"aboard","phonetic":"/əˈbɔːrd/","definition":"adv./prep. 在船(或飞机、车)上","example":"All passengers aboard the plane are safe.","level":"cet4"},
    {"word":"abolish","phonetic":"/əˈbɒlɪʃ/","definition":"v. 废除；取消","example":"They voted to abolish the law.","level":"cet4"},
    {"word":"about","phonetic":"/əˈbaʊt/","definition":"prep./adv. 关于；大约","example":"Tell me about your family.","level":"cet4"},
    {"word":"above","phonetic":"/əˈbʌv/","definition":"prep./adv. 在...上面","example":"The plane flew above the clouds.","level":"cet4"},
    {"word":"abroad","phonetic":"/əˈbrɔːd/","definition":"adv. 在国外；到国外","example":"She studied abroad for two years.","level":"cet4"},
    {"word":"abrupt","phonetic":"/əˈbrʌpt/","definition":"adj. 突然的；唐突的","example":"His abrupt departure surprised everyone.","level":"cet4"},
    {"word":"absence","phonetic":"/ˈæbsəns/","definition":"n. 缺席；不在","example":"His absence was noticed by everyone.","level":"cet4"},
    {"word":"absent","phonetic":"/ˈæbsənt/","definition":"adj. 缺席的；不在的","example":"He was absent from school yesterday.","level":"cet4"},
    {"word":"absolute","phonetic":"/ˈæbsəluːt/","definition":"adj. 绝对的；完全的","example":"There is no absolute truth in this world.","level":"cet4"},
    {"word":"absorb","phonetic":"/əbˈsɔːrb/","definition":"v. 吸收；理解","example":"Plants absorb carbon dioxide from the air.","level":"cet4"},
    {"word":"abstract","phonetic":"/ˈæbstrækt/","definition":"adj. 抽象的 n. 摘要","example":"Abstract art is difficult to understand.","level":"cet4"},
    {"word":"absurd","phonetic":"/əbˈsɜːrd/","definition":"adj. 荒谬的；可笑的","example":"That's an absurd idea.","level":"cet4"},
    {"word":"abundant","phonetic":"/əˈbʌndənt/","definition":"adj. 丰富的；充裕的","example":"The region has abundant natural resources.","level":"cet4"},
    {"word":"abuse","phonetic":"/əˈbjuːz/","definition":"v./n. 滥用；虐待","example":"Drug abuse is a serious problem.","level":"cet4"},
    {"word":"academic","phonetic":"/ˌækəˈdemɪk/","definition":"adj. 学术的；学院的","example":"He has an excellent academic record.","level":"cet4"},
    {"word":"academy","phonetic":"/əˈkædəmi/","definition":"n. 学院；研究院","example":"She attended a military academy.","level":"cet4"},
    {"word":"accelerate","phonetic":"/əkˈseləreɪt/","definition":"v. 加速；促进","example":"The car began to accelerate rapidly.","level":"cet4"},
    {"word":"accent","phonetic":"/ˈæksent/","definition":"n. 口音；重音","example":"She speaks English with a French accent.","level":"cet4"},
    {"word":"accept","phonetic":"/əkˈsept/","definition":"v. 接受；承认","example":"I accept your apology.","level":"cet4"},
    {"word":"access","phonetic":"/ˈækses/","definition":"n. 通道；使用权 v. 访问","example":"Students have access to the library.","level":"cet4"},
    {"word":"accident","phonetic":"/ˈæksɪdənt/","definition":"n. 事故；意外","example":"He was injured in a car accident.","level":"cet4"},
    {"word":"accidental","phonetic":"/ˌæksɪˈdentl/","definition":"adj. 意外的；偶然的","example":"Their meeting was purely accidental.","level":"cet4"},
    {"word":"accommodate","phonetic":"/əˈkɒmədeɪt/","definition":"v. 容纳；提供住宿","example":"The hotel can accommodate 500 guests.","level":"cet4"},
    {"word":"accommodation","phonetic":"/əˌkɒməˈdeɪʃn/","definition":"n. 住宿；膳宿","example":"We need to arrange accommodation for the visitors.","level":"cet4"},
    {"word":"accompany","phonetic":"/əˈkʌmpəni/","definition":"v. 陪伴；伴随","example":"I'll accompany you to the station.","level":"cet4"},
    {"word":"accomplish","phonetic":"/əˈkʌmplɪʃ/","definition":"v. 完成；实现","example":"She accomplished her goal of running a marathon.","level":"cet4"},
    {"word":"accord","phonetic":"/əˈkɔːrd/","definition":"n. 一致；协议 v. 给予","example":"The two countries signed a peace accord.","level":"cet4"},
    {"word":"accordance","phonetic":"/əˈkɔːrdəns/","definition":"n. 一致；符合","example":"Everything was done in accordance with the law.","level":"cet4"},
    {"word":"accordingly","phonetic":"/əˈkɔːrdɪŋli/","definition":"adv. 因此；相应地","example":"He was told to leave and did so accordingly.","level":"cet4"},
    {"word":"account","phonetic":"/əˈkaʊnt/","definition":"n. 账户；描述 v. 解释","example":"I need to open a bank account.","level":"cet4"},
    {"word":"accumulate","phonetic":"/əˈkjuːmjəleɪt/","definition":"v. 积累；积聚","example":"Dust had accumulated on the shelves.","level":"cet4"},
    {"word":"accuracy","phonetic":"/ˈækjərəsi/","definition":"n. 准确(性)；精确(性)","example":"The accuracy of the data is questionable.","level":"cet4"},
    {"word":"accurate","phonetic":"/ˈækjərət/","definition":"adj. 精确的；准确的","example":"We need accurate measurements for this project.","level":"cet4"},
    {"word":"accuse","phonetic":"/əˈkjuːz/","definition":"v. 控告；指责","example":"He was accused of stealing.","level":"cet4"},
    {"word":"accustomed","phonetic":"/əˈkʌstəmd/","definition":"adj. 习惯的；惯常的","example":"I'm not accustomed to such treatment.","level":"cet4"},
    {"word":"ache","phonetic":"/eɪk/","definition":"v./n. 疼痛","example":"My head aches.","level":"cet4"},
    {"word":"achieve","phonetic":"/əˈtʃiːv/","definition":"v. 达到；完成","example":"She achieved great success in her career.","level":"cet4"},
    {"word":"achievement","phonetic":"/əˈtʃiːvmənt/","definition":"n. 成就；完成","example":"Winning the award was a great achievement.","level":"cet4"},
    {"word":"acid","phonetic":"/ˈæsɪd/","definition":"n. 酸 adj. 酸的","example":"Lemon juice contains citric acid.","level":"cet4"},
    {"word":"acknowledge","phonetic":"/əkˈnɒlɪdʒ/","definition":"v. 承认；致谢","example":"He acknowledged his mistake.","level":"cet4"},
    {"word":"acquaintance","phonetic":"/əˈkweɪntəns/","definition":"n. 熟人；相识","example":"He's just an acquaintance, not a close friend.","level":"cet4"},
    {"word":"acquire","phonetic":"/əˈkwaɪər/","definition":"v. 获得；学到","example":"Children acquire language naturally.","level":"cet4"},
    {"word":"acre","phonetic":"/ˈeɪkər/","definition":"n. 英亩","example":"The farm covers 200 acres.","level":"cet4"},
    {"word":"across","phonetic":"/əˈkrɒs/","definition":"prep./adv. 横过；穿过","example":"She walked across the street.","level":"cet4"},
    {"word":"act","phonetic":"/ækt/","definition":"v. 行动；表演 n. 行为","example":"We must act quickly.","level":"cet4"},
    {"word":"action","phonetic":"/ˈækʃn/","definition":"n. 行动；作用","example":"We need to take action now.","level":"cet4"},
]

# 保存为 JSON 文件
with open('words-cet4-full.json', 'w', encoding='utf-8') as f:
    json.dump(CET4_WORDS, f, ensure_ascii=False, indent=2)

print(f"[OK] Generated {len(CET4_WORDS)} CET-4 words")
print("Tip: For more words, import from ECDICT open-source dictionary")
print("Download: https://github.com/skywind3000/ECDICT")
