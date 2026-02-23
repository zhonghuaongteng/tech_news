#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Demo script for testing the tech-news skill with sample data.

This creates sample hot topics and analyzed topics for demonstration purposes.
"""

import json
import os
import sys
from datetime import datetime

# Fix Windows console encoding
if sys.platform == "win32":
    sys.stdout.reconfigure(encoding='utf-8')


# Sample hot topics for demonstration
SAMPLE_HOT_TOPICS = [
    {
        "title": "OpenAI发布GPT-5模型，推理能力大幅提升",
        "rank": 1,
        "heat": 2500000,
        "url": "https://example.com/gpt5",
        "description": "OpenAI正式发布GPT-5，在数学推理和代码生成方面取得重大突破",
        "category": "AI",
        "fetched_at": datetime.now().isoformat()
    },
    {
        "title": "英伟达发布新一代Blackwell架构GPU",
        "rank": 2,
        "heat": 1800000,
        "url": "https://example.com/blackwell",
        "description": "英伟达Blackwell架构GPU发布，AI训练性能提升4倍",
        "category": "Hardware",
        "fetched_at": datetime.now().isoformat()
    },
    {
        "title": "苹果Vision Pro国行版正式发售",
        "rank": 3,
        "heat": 1500000,
        "url": "https://example.com/visionpro",
        "description": "苹果Vision Pro头显在中国市场正式发售，售价29999元起",
        "category": "AR/VR",
        "fetched_at": datetime.now().isoformat()
    },
    {
        "title": "SpaceX星舰第四次试飞成功",
        "rank": 4,
        "heat": 1200000,
        "url": "https://example.com/starship",
        "description": "SpaceX星舰第四次试飞成功，助推器与飞船均成功软着陆",
        "category": "Space",
        "fetched_at": datetime.now().isoformat()
    },
    {
        "title": "谷歌Gemini 2.0发布支持实时视频理解",
        "rank": 5,
        "heat": 980000,
        "url": "https://example.com/gemini2",
        "description": "谷歌Gemini 2.0发布，新增实时视频理解和多模态交互功能",
        "category": "AI",
        "fetched_at": datetime.now().isoformat()
    }
]


# Sample analyzed topics with scores
SAMPLE_ANALYZED_TOPICS = [
    {
        "name": "GPT-5",
        "core_breakthrough": "在数学推理和代码生成方面取得重大突破，新增复杂问题分解能力",
        "implementing_unit": "OpenAI",
        "region": "美国",
        "interesting_score": 9,
        "frontier_score": 48,
        "impact_score": 38,
        "total_score": 95,
        "analysis": "GPT-5是OpenAI的最新一代大语言模型，在多个基准测试中超越了前代产品。其核心突破在于引入了新的推理架构，能够更好地处理复杂的数学问题和编程挑战。技术路径采用混合专家模型(MoE)架构，参数规模达到万亿级别，训练数据涵盖多语言代码库和科学文献。对开发者和研究人员具有极高的实用价值。",
        "tech_trivia": "你知道吗？GPT-5的训练数据量是GPT-4的15倍以上，而且它首次深度引入了'思维链'技术，就像人类解决复杂问题时会先列出步骤一样，AI也会先'思考'再给出答案。更神奇的是，它在某些数学基准测试中已经接近人类奥林匹克竞赛选手水平！OpenAI的总部位于旧金山，其CEO Sam Altman曾透露GPT-5的开发成本超过1亿美元，使用了数万张H100 GPU。",
        "application_directions": "1. 自动化编程助手 - 帮助开发者写代码、debug、代码重构、代码审查\n2. 科研数据分析 - 处理复杂的科学计算和数学证明、基因测序数据分析\n3. 智能教育系统 - 个性化的数学和编程教学、自适应学习平台\n4. 金融风控 - 复杂的金融模型分析和风险预测、欺诈检测\n5. 法律咨询 - 合同审查、法律条文解读、案例检索\n6. 医疗诊断 - 辅助医生分析病例、提供诊断建议\n7. 内容创作 - 小说写作、剧本创作、营销文案生成\n8. 客服系统 - 智能客服机器人、多语言支持",
        "shanghai_connection": "上海在大语言模型领域国内领先：上海交通大学有专门的自然语言处理实验室，复旦大学的NLP团队在中文大模型方面有深厚积累；闵行区的'大模型创新产业园'已集聚了多家AI企业；上海人工智能实验室研发的'书生'系列大模型在国内处于领先水平。差距：相比OpenAI的GPT-5，国内大模型在推理能力和多模态融合上仍有1-2年差距。产业机会：上海张江高新区有完整的AI芯片产业链(如沐曦、壁仞)，可承接大模型训练算力需求；金融、医疗、汽车等传统优势产业为大模型应用提供了丰富场景。",
        "tech_tags": ["AI", "大语言模型", "推理", "代码生成", "MoE架构"],
        "related_links": ["https://openai.com", "https://arxiv.org"],
        "original_title": "OpenAI发布GPT-5模型，推理能力大幅提升",
        "original_rank": 1,
        "original_heat": 2500000,
        "analyzed_at": datetime.now().isoformat()
    },
    {
        "name": "Blackwell GPU架构",
        "core_breakthrough": "AI训练性能提升4倍，支持更大规模的模型训练和推理",
        "implementing_unit": "NVIDIA",
        "region": "美国",
        "interesting_score": 8,
        "frontier_score": 46,
        "impact_score": 36,
        "total_score": 90,
        "analysis": "英伟达Blackwell架构是继Hopper之后的重大升级，专为AI计算优化。采用台积电4NP工艺，单颗芯片集成2080亿个晶体管，采用第二代Transformer引擎，支持FP4精度。新的架构设计使得单卡显存达到192GB，通过NVLink 5.0技术实现多卡互联。对AI研发团队和数据中心具有重大意义，可大幅降低大模型训练成本。",
        "tech_trivia": "Blackwell芯片以数学家大卫·布莱克威尔（David Blackwell）命名，他是首位入选美国国家科学院的非裔美国数学家，在博弈论和统计学领域做出开创性贡献。更令人惊叹的是，Blackwell GPU采用了台积电4NP工艺，单颗芯片集成了惊人的2080亿个晶体管！这个数字是iPhone芯片晶体管数量的100倍以上。英伟达创始人黄仁勋是华裔，他的家乡就在台湾，因此Blackwell芯片的生产地台湾对英伟达具有重要战略意义。",
        "application_directions": "1. 超大规模AI模型训练 - GPT、Llama、文心等大模型的训练加速\n2. 实时AI推理 - 聊天机器人、图像生成、语音合成的实时响应\n3. 科学计算 - 基因测序、气候模拟、新药研发、分子动力学模拟\n4. 自动驾驶 - Tesla FSD、Waymo等自动驾驶系统的车载计算平台\n5. 数字孪生 - 工业设备数字孪生、智慧城市实时仿真\n6. 游戏引擎 - 实时光追、物理模拟、AI NPC行为\n7. 视频渲染 - 电影特效、3D动画渲染、8K视频实时处理",
        "shanghai_connection": "上海在AI芯片设计领域有重要布局：上海集成电路研发中心(SMARC)与国内外EDA工具厂商深度合作；上海交通大学有专门的芯片设计实验室；沐曦集成电路(Maxillitech)专注于AI训练芯片，已推出曦云系列产品；壁仞半导体专注于云端AI推理芯片。差距：与NVIDIA相比，上海企业在GPU架构设计、软件生态(CUDA)建设上仍有5-8年差距。产业链：上海有完整的芯片制造产业链(中芯国际、华虹)，先进封装技术(长电科技)，以及AI服务器厂商(浪潮、联想)，可形成从设计到制造的完整闭环。",
        "tech_tags": ["GPU", "AI硬件", "深度学习", "英伟达", "台积电4NP"],
        "related_links": ["https://nvidia.com"],
        "original_title": "英伟达发布新一代Blackwell架构GPU",
        "original_rank": 2,
        "original_heat": 1800000,
        "analyzed_at": datetime.now().isoformat()
    },
    {
        "name": "Vision Pro",
        "core_breakthrough": "搭载M2和R1双芯片，实现高精度空间计算和眼动追踪",
        "implementing_unit": "Apple",
        "region": "美国",
        "interesting_score": 9,
        "frontier_score": 42,
        "impact_score": 34,
        "total_score": 85,
        "analysis": "苹果Vision Pro是苹果首款空间计算设备，采用双芯片设计实现低延迟的空间体验。M2芯片负责运行视觉算法和传感器数据处理，R1芯片专门处理实时传感器数据，延迟仅12毫秒。配备micro-OLED屏幕，单眼分辨率超过4K，搭载12个摄像头、5个传感器和6个麦克风。国行版的发售标志着中国市场对高端XR设备的接受度提升。",
        "tech_trivia": "Vision Pro的眼动追踪精度极高，可以识别你瞳孔的微小移动！这意味着你只需要用眼睛看，就能'点击'按钮。更酷的是，它的显示延迟只有12毫秒，人类几乎感觉不到延迟，这也是它眩晕感较低的原因。你知道吗？Vision Pro的电池设计成线缆连接的外挂形式，这在苹果产品史上极为罕见。其研发历时7年，代号'T288'，据说研发投入超过50亿美元，参与的工程师超过1000人！苹果CEO蒂姆·库克称其为'革命性的空间计算设备'。",
        "application_directions": "1. 沉浸式娱乐 - 360度视频、空间电影体验、虚拟演唱会\n2. 远程协作 - 虚拟会议室、3D模型共享、远程医疗会诊\n3. 教育培训 - 医学手术模拟、机械维修培训、历史场景重现\n4. 设计创作 - 3D建模、空间设计预览、建筑设计可视化\n5. 零售购物 - 虚拟试衣、AR商品展示、沉浸式购物体验\n6. 房地产看房 - VR看房、虚拟样板间、远程房产展示",
        "shanghai_connection": "上海在AR/VR硬件领域有完整布局：上海是VR内容制作的重镇，拥有大量VR内容创作团队；上海交通大学有专门的VR/AR实验室；字节跳动(有PICO)、腾讯等科技巨头在上海有XR研发中心；迪士尼乐园上海是空间计算应用的天然场景。差距：在XR硬件核心器件(micro-OLED、光波导)上依赖进口，但上海在光学设计、软件算法方面有人才优势。机会：上海深厚的文化产业、游戏产业可为Vision Pro提供丰富的内容生态，可发展成中国的XR内容制作中心。",
        "tech_tags": ["AR/VR", "空间计算", "苹果", "头显", "micro-OLED"],
        "related_links": ["https://apple.com"],
        "original_title": "苹果Vision Pro国行版正式发售",
        "original_rank": 3,
        "original_heat": 1500000,
        "analyzed_at": datetime.now().isoformat()
    },
    {
        "name": "星舰(Starship)",
        "core_breakthrough": "成功实现超重型助推器和飞船的软着陆，验证了完全可重复使用技术",
        "implementing_unit": "SpaceX",
        "region": "美国",
        "interesting_score": 10,
        "frontier_score": 48,
        "impact_score": 38,
        "total_score": 96,
        "analysis": "SpaceX星舰是有史以来最大的火箭系统，高120米，直径9米，起飞重量约5000吨。采用全流量分级燃烧循环的猛禽发动机33台，推力达7400吨。核心技术创新包括：不锈钢箭体材料(降低成本)、网格翼控制、甲烷燃料(可火星制造)、'筷子'机械臂回收系统。第四次试飞成功验证了完全可重复使用技术的可行性，将大幅降低太空运输成本，为未来的火星任务奠定基础。",
        "tech_trivia": "星舰是有史以来最大的火箭，高度达120米，比自由女神像还高！它使用的猛禽发动机采用'全流量分级燃烧循环'技术，这是航天领域最复杂也最高效的发动机设计，之前只有苏联的NK-33发动机采用过类似技术。你知道吗？星舰的工厂位于德州博卡奇卡，那里被称为'星际基地'，每周可生产一台新的星舰。马斯克的目标是年产10000艘星舰，最终实现每天发射3次！星舰的名字来源于《星际迷航》中的星际飞船，马斯克是《星际迷航》的超级粉丝。",
        "application_directions": "1. 星际运输 - 火星殖民任务的主力运输工具、火星基地建设\n2. 卫星发射 - 星链星座快速部署、大型通信卫星组网\n3. 太空旅游 - 环绕地球的太空旅行体验、私人太空飞行\n4. 月球基地 - NASA阿尔忒弥斯计划的登月系统、月球科研站\n5. 深空探测 - 木星、土星等外行星探测任务\n6. 太空制造 - 零重力环境下的材料制造、药物研发\n7. 空间太阳能电站 - 太阳能发电卫星的部署与维护\n8. 太空废物处理 - 地球危险废物太空处置",
        "shanghai_connection": "上海在商业航天领域正快速崛起：上海航天技术研究院(SAST)是中国领先的航天研制单位，承担长征系列运载火箭的研制；上海有G60科创走廊，集聚了大量商业航天企业；上海在卫星导航、卫星通信等领域有深厚技术积累。差距：在可重复使用火箭技术上，上海长征八号正在追赶，但距离SpaceX的复用水平仍有3-5年差距；在火箭发动机技术、低成本制造方面仍有差距。机会：上海有完整的航天产业链，可作为SpaceX的供应商；上海的国际金融中心地位可支持商业航天企业的融资需求；上海港可作为海上发射基地，承接国际发射任务。",
        "tech_tags": ["航天", "可重复使用火箭", "火星殖民", "SpaceX", "猛禽发动机"],
        "related_links": ["https://spacex.com"],
        "original_title": "SpaceX星舰第四次试飞成功",
        "original_rank": 4,
        "original_heat": 1200000,
        "analyzed_at": datetime.now().isoformat()
    },
    {
        "name": "Gemini 2.0",
        "core_breakthrough": "新增实时视频理解和多模态交互能力，支持更长上下文",
        "implementing_unit": "Google",
        "region": "美国",
        "interesting_score": 7,
        "frontier_score": 43,
        "impact_score": 32,
        "total_score": 82,
        "analysis": "谷歌Gemini 2.0在多模态能力上有显著提升，特别是实时视频理解功能。采用1.5万亿参数的混合专家架构，支持100万token的上下文窗口。核心技术创新包括：实时视频流处理能力、多模态原生训练、跨语言理解能力。能够理解长达1小时的连续视频，相当于120万帧画面。对视频内容创作和分析领域有较大价值。",
        "tech_trivia": "Gemini的命名来源于双子座星座，象征双模态（文本+图像）能力。你知道吗？Gemini 2.0能理解长达1小时的连续视频，相当于120万帧画面！它的视频理解能力甚至可以识别视频中的物体运动轨迹和因果关系。更令人惊讶的是，Gemini在某些测试中已经超越了人类专家水平！谷歌DeepMind团队在伦敦和山景城同步开发了这个模型，据说研发成本超过5亿美元。Gemini Ultra版本需要数千张H100 GPU进行训练，是谷歌有史以来最大的模型。",
        "application_directions": "1. 视频内容分析 - 自动生成视频摘要和标签、内容审核\n2. 实时监控 - 安防监控的异常检测、智能交通流量分析\n3. 视频创作辅助 - AI剪辑、智能字幕生成、素材推荐\n4. 教育培训 - 在线课程的智能问答、个性化学习路径\n5. 医疗影像分析 - 医学影像诊断、手术视频分析、病理切片识别\n6. 体育赛事分析 - 运动员动作分析、战术制定、比赛回放解说\n7. 新闻媒体 - 自动新闻摘要、虚假新闻检测、视频新闻翻译",
        "shanghai_connection": "上海在多模态AI和视频理解领域有深厚积累：上海交通大学在计算机视觉领域国际知名，有专门的媒体与智能实验室；复旦大学的多模态大模型研发处于国内领先；商汤科技、依图等AI企业有强大的视觉算法能力；优刻达、MiniMax等AI创业公司在大模型领域崭露头角。差距：相比Google Gemini，上海企业在算力规模、训练数据多样性上有差距，但在应用落地、场景创新方面有优势。机会：上海的影视产业、广告行业、电商直播为视频AI提供了丰富的应用场景，可发展成多模态AI的应用创新中心。",
        "tech_tags": ["AI", "多模态", "视频理解", "Google", "MoE架构"],
        "related_links": ["https://google.com"],
        "original_title": "谷歌Gemini 2.0发布支持实时视频理解",
        "original_rank": 5,
        "original_heat": 980000,
        "analyzed_at": datetime.now().isoformat()
    }
]


def create_sample_data():
    """Create sample data files for demonstration."""
    # Determine output directory
    script_dir = os.path.dirname(__file__)
    output_dir = os.path.join(script_dir, "..", "output")
    os.makedirs(output_dir, exist_ok=True)

    # Save hot topics
    hot_topics_path = os.path.join(output_dir, "hot_topics.json")
    with open(hot_topics_path, "w", encoding="utf-8") as f:
        json.dump({
            "fetched_at": datetime.now().isoformat(),
            "count": len(SAMPLE_HOT_TOPICS),
            "topics": SAMPLE_HOT_TOPICS
        }, f, ensure_ascii=False, indent=2)
    print(f"✅ Created: {hot_topics_path}")

    # Save analyzed topics
    analyzed_topics_path = os.path.join(output_dir, "analyzed_topics.json")
    with open(analyzed_topics_path, "w", encoding="utf-8") as f:
        json.dump({
            "analyzed_at": datetime.now().isoformat(),
            "count": len(SAMPLE_ANALYZED_TOPICS),
            "topics": SAMPLE_ANALYZED_TOPICS
        }, f, ensure_ascii=False, indent=2)
    print(f"✅ Created: {analyzed_topics_path}")

    # Generate report
    from generate_report import load_config, generate_html, save_html_report

    config = load_config()
    config_output_dir = config["output_dir"]
    if not os.path.isabs(config_output_dir):
        config_output_dir = os.path.join(script_dir, "..", config_output_dir)

    html = generate_html(SAMPLE_ANALYZED_TOPICS)
    report_path = os.path.join(config_output_dir, "tech_news_report.html")
    save_html_report(html, report_path)
    print(f"✅ Created: {report_path}")

    # Try to open in browser
    import webbrowser
    try:
        webbrowser.open(f"file:///{os.path.abspath(report_path).replace(os.sep, '/')}")
        print(f"\n🌐 Demo report opened in browser")
    except:
        pass

    print("\n📊 Demo data summary:")
    print(f"   - 5 sample hot topics")
    print(f"   - 5 analyzed topics with AI scores")
    print(f"   - HTML report generated")
    print(f"\n💡 To use with real data:")
    print(f"   1. Edit config.json to add your API URLs")
    print(f"   2. Run: python scripts/fetch_hot_topics.py")
    print(f"   3. Run: python scripts/analyze_topics.py")
    print(f"   4. Run: python scripts/generate_report.py")


if __name__ == "__main__":
    print("🎭 Creating demo data for tech-news skill...")
    create_sample_data()
