---
permalink: /
title: ""
excerpt: ""
author_profile: true
mathjax: false
redirect_from: 
  - /about/
  - /about.html
---

{% if site.google_scholar_stats_use_cdn %}
{% assign gsDataBaseUrl = "https://cdn.jsdelivr.net/gh/" | append: site.repository | append: "@" %}
{% else %}
{% assign gsDataBaseUrl = "https://raw.githubusercontent.com/" | append: site.repository | append: "/" %}
{% endif %}
{% assign url = gsDataBaseUrl | append: "google-scholar-stats/gs_data_shieldsio.json" %}

<span class='anchor' id='about-me'></span>

I am a fourth-year undergraduate at <a href='https://yuanpei.pku.edu.cn/'>Yuanpei College</a>, <a href='https://www.pku.edu/'>Peking University</a>, majoring in Intelligence Science and Technology, and I expect to graduate in June 2027. I was a visiting undergraduate at <a href='https://www.berkeley.edu/'>UC Berkeley</a> through the Berkeley Global Access Program from January to August 2026.

My research focuses on **Embodied AI**, **Dexterous Manipulation**, and **Humanoid Robots**. Broadly, I am interested in building general-purpose robots that perceive, learn, and act robustly in the unstructured physical world. I have worked with Prof. <a href='https://yuewang.xyz/'>Yue Wang</a> at USC's PSI Lab and <a href='https://world-engine.ai/'>WorldEngine AI</a>, Prof. <a href='https://zsdonghao.github.io/'>Hao Dong</a> at PKU-Agibot Joint Lab, Prof. <a href='https://www.gshi.me/'>Guanya Shi</a> at <a href='https://lecar-lab.github.io/'>CMU's LeCAR Lab</a>, and Prof. <a href='https://people.eecs.berkeley.edu/~pabbeel/'>Pieter Abbeel</a> and Prof. <a href='https://people.eecs.berkeley.edu/~malik/'>Jitendra Malik</a> at <a href='https://www.sharpa.com/'>Sharpa</a>.

I am applying for PhD programs in the 2026–2027 cycle (Fall 2027 admission).


# 🔥 News
- *2026.12*: &nbsp;🚀 <a href='https://yuewangwe.github.io/WE-Dream/'>WE-Dream</a> is released!
- *2026.12*: &nbsp;🚀 <a href='https://dexmimicanything.github.io/'>DexMimicAnything</a> is released!
- *2026.04*: &nbsp;🎉 <a href='https://roboverseorg.github.io/ViTacFormerPage/'>ViTacFormer</a> is accepted by RSS 2026 (Oral).
- *2026.03*: &nbsp;🚀 <a href='https://psi-lab.ai/humdex/'>HumDex</a> is released!
- *2026.01*: &nbsp;🎉 <a href='https://sites.google.com/view/imagine2act'>Imagine2Act</a> is accepted by ICRA 2026.
- *2025.08*: &nbsp;🎉 <a href='https://openreview.net/forum?id=dT45OMevL5'>3DS-VLA</a> is accepted by CoRL 2025.
- *2025.06*: &nbsp;🎉 <a href='https://rwor.github.io/'>RwoR</a> is accepted by IROS 2025 (Oral).

# 📝 Publications 

<sup>*</sup> Equal contribution.

<div class='paper-box'><div class='paper-box-image'><div><div class="badge">Preprint</div><div class="teaser-frame"><video class="paper-teaser" loop muted playsinline preload="none" data-src="images/we-dream-grid.mp4?v=20261208-l1-day-restored" poster="images/we-dream-grid-poster.jpg?v=20261208-l1-day-restored" width="768" height="432" aria-label="WE-Dream nine demonstrations: ID, L1, and L2 with three tasks each"><a href="https://yuewangwe.github.io/WE-Dream/">Watch the demos on the project page.</a></video><span class="we-level we-level-id">ID</span><span class="we-level we-level-l1">L1</span><span class="we-level we-level-l2">L2</span></div><noscript><a href="images/we-dream-grid.mp4">Play WE-Dream teaser</a></noscript></div></div>
<div class='paper-box-text' markdown="1">

[WE-Dream: Generalizable Humanoid World-Action Models with Latent-Action Pretraining and Routed Attention](https://arxiv.org/abs/2612.10741)

**Liang Heng**<sup>*</sup>, Boqian Li<sup>*</sup>, Weiduo Yuan<sup>*</sup>, Hongyi Jing, Songlin Wei, Jionghao Wang, Xiawei Liu, Muchen Xu, Haoyi Lin, Henghui Bao, Haonan Chang, Di Huang, Yue Wang

[[arXiv]](https://arxiv.org/abs/2612.10741) [[Project]](https://yuewangwe.github.io/WE-Dream/) [[Code]](https://github.com/YueWangWE/WE-Dream) [[Models]](https://huggingface.co/collections/we-dream/we-dream-models-6aefa87e77183066b341aabe) [[Data]](https://huggingface.co/collections/we-dream/we-dream-datasets-6aefa87f87f725ebce22448b)

<details class="cite-box" markdown="0"><summary>Cite (BibTeX)</summary><pre class="bibtex">@misc{heng2026wedreamgeneralizablehumanoidworldaction,
  title={WE-Dream: Generalizable Humanoid World-Action Models with Latent-Action Pretraining and Routed Attention},
  author={Liang Heng and Boqian Li and Weiduo Yuan and Hongyi Jing and Songlin Wei and Jionghao Wang and Xiawei Liu and Muchen Xu and Haoyi Lin and Henghui Bao and Haonan Chang and Di Huang and Yue Wang},
  year={2026},
  eprint={2612.10741},
  archivePrefix={arXiv},
  primaryClass={cs.RO},
  url={https://arxiv.org/abs/2612.10741}
}</pre><button class="copy-bib" onclick="copyBib(this)">Copy</button></details>
</div>
</div>

<div class='paper-box'><div class='paper-box-image'><div><div class="badge">Preprint</div><div class="teaser-frame"><video class="paper-teaser" loop muted playsinline preload="none" data-src="images/dexmimicanything-six-grid-teaser.mp4?v=20261208-six" poster="images/dexmimicanything-six-grid-poster.webp?v=20261208-six" width="768" height="432" aria-label="DexMimicAnything: six complete demos showing nail driving, nail pulling, screwdriver, light bulb, spray bottle, and T-handle wrench manipulation"><a href="https://dexmimicanything.github.io/">Watch the demo on the project page.</a></video></div><noscript><a href="images/dexmimicanything-six-grid-teaser.mp4">Play DexMimicAnything teaser</a></noscript></div></div>
<div class='paper-box-text' markdown="1">

[DexMimicAnything: Learning Generalizable In-Hand Manipulation Skills from Human Demonstrations](https://arxiv.org/abs/2611.39288)

Han Yang<sup>*</sup>, Jielin Wu<sup>*</sup>, **Liang Heng**<sup>*</sup>, Xiangrui Jiang, Siqiao Huang, Yide Liu, Guanqi He, Xiaohan Liu

[[arXiv]](https://arxiv.org/abs/2611.39288) [[Project]](https://dexmimicanything.github.io/)

<details class="cite-box" markdown="0"><summary>Cite (BibTeX)</summary><pre class="bibtex">@misc{yang2026dexmimicanythinglearninggeneralizableinhand,
  title={DexMimicAnything: Learning Generalizable In-Hand Manipulation Skills from Human Demonstrations},
  author={Han Yang and Jielin Wu and Liang Heng and Xiangrui Jiang and Siqiao Huang and Yide Liu and Guanqi He and Xiaohan Liu},
  year={2026},
  eprint={2611.39288},
  archivePrefix={arXiv},
  primaryClass={cs.RO},
  url={https://arxiv.org/abs/2611.39288}
}</pre><button class="copy-bib" onclick="copyBib(this)">Copy</button></details>
</div>
</div>

<div class='paper-box'><div class='paper-box-image'><div><div class="badge">Preprint</div><div class="teaser-frame"><video class="paper-teaser" loop muted playsinline preload="none" data-src="images/humdex-teaser.mp4?v=20261208-framing" poster="images/humdex-poster.webp?v=20261208-framing" width="768" height="432" aria-label="HumDex: five individually framed demonstrations at 3x speed"></video></div><div class="cit-badge"><i class="fa fa-quote-right" aria-hidden="true"></i> <span class='show_paper_citations' data='cW-kkGwAAAAJ:WF5omc3nYNoC'></span></div></div></div>
<div class='paper-box-text' markdown="1">

[HumDex: Humanoid Dexterous Manipulation Made Easy](https://arxiv.org/abs/2603.12260)

**Liang Heng**<sup>*</sup>, Yihe Tang<sup>*</sup>, Jiajun Xu, Henghui Bao, Di Huang, Yue Wang

[[arXiv]](https://arxiv.org/abs/2603.12260) [[Project]](https://psi-lab.ai/humdex/) [[Code]](https://github.com/physical-superintelligence-lab/humdex)

<details class="cite-box" markdown="0"><summary>Cite (BibTeX)</summary><pre class="bibtex">@article{heng2026humdex,
  title={Humdex: Humanoid dexterous manipulation made easy},
  author={Heng, Liang and Tang, Yihe and Xu, Jiajun and Bao, Henghui and Huang, Di and Wang, Yue},
  journal={arXiv preprint arXiv:2603.12260},
  year={2026}
}</pre><button class="copy-bib" onclick="copyBib(this)">Copy</button></details>
</div>
</div>

<div class='paper-box'><div class='paper-box-image'><div><div class="badge">RSS 2026 Oral</div><div class="teaser-frame"><video class="paper-teaser" loop muted playsinline preload="none" data-src="images/vitacformer-teaser.mp4?v=20261208-feather24" poster="images/vitacformer-poster.webp?v=20261208-feather24" width="768" height="432" aria-label="ViTacFormer: full-frame hamburger demonstration at 4x speed with softly blended side padding"></video></div><div class="cit-badge"><i class="fa fa-quote-right" aria-hidden="true"></i> <span class='show_paper_citations' data='cW-kkGwAAAAJ:LkGwnXOMwfcC'></span></div></div></div>
<div class='paper-box-text' markdown="1">

[ViTacFormer: Learning Cross-Modal Representation for Visuo-Tactile Dexterous Manipulation](https://arxiv.org/abs/2506.15953)

**Liang Heng**<sup>*</sup>, Haoran Geng<sup>*</sup>, Kaifeng Zhang, Pieter Abbeel, Jitendra Malik

[[arXiv]](https://arxiv.org/abs/2506.15953) [[Project]](https://roboverseorg.github.io/ViTacFormerPage/) [[Code]](https://github.com/RoboVerseOrg/ViTacFormer) [[X]](https://x.com/HaoranGeng2/status/1942603430750756896)

<details class="cite-box" markdown="0"><summary>Cite (BibTeX)</summary><pre class="bibtex">@article{heng2025vitacformer,
  title={ViTacFormer: Learning cross-modal representation for visuo-tactile dexterous manipulation},
  author={Heng, Liang and Geng, Haoran and Zhang, Kaifeng and Abbeel, Pieter and Malik, Jitendra},
  journal={arXiv preprint arXiv:2506.15953},
  year={2025}
}</pre><button class="copy-bib" onclick="copyBib(this)">Copy</button></details>
</div>
</div>

<div class='paper-box'><div class='paper-box-image'><div><div class="badge">ICRA 2026</div><div class="teaser-frame"><video class="paper-teaser" loop muted playsinline preload="none" data-src="images/imagine2act-teaser.mp4?v=20261208-fullgrid" poster="images/imagine2act-poster.webp?v=20261208-fullgrid" width="768" height="432" aria-label="Imagine2Act: six complete real-robot demonstration clips"></video></div><div class="cit-badge"><i class="fa fa-quote-right" aria-hidden="true"></i> <span class='show_paper_citations' data='cW-kkGwAAAAJ:W7OEmFMy1HYC'></span></div></div></div>
<div class='paper-box-text' markdown="1">

[Imagine2Act: Leveraging Object-Action Motion Consistency from Imagined Goals for Robotic Manipulation](https://arxiv.org/abs/2509.17125)

**Liang Heng**<sup>*</sup>, Jiadong Xu<sup>*</sup>, Yiwen Wang<sup>*</sup>, Xiaoqi Li<sup>*</sup>, Muhe Cai, Yan Shen, Juan Zhu, Guanghui Ren, Hao Dong

[[arXiv]](https://arxiv.org/abs/2509.17125) [[Project]](https://sites.google.com/view/imagine2act) [[Code]](https://github.com/LiangHeng121/Imagine2Act)

<details class="cite-box" markdown="0"><summary>Cite (BibTeX)</summary><pre class="bibtex">@article{heng2025imagine2act,
  title={Imagine2Act: Leveraging Object-Action Motion Consistency from Imagined Goals for Robotic Manipulation},
  author={Heng, Liang and Xu, Jiadong and Wang, Yiwen and Li, Xiaoqi and Cai, Muhe and Shen, Yan and Zhu, Juan and Ren, Guanghui and Dong, Hao},
  journal={arXiv preprint arXiv:2509.17125},
  year={2025}
}</pre><button class="copy-bib" onclick="copyBib(this)">Copy</button></details>
</div>
</div>

<div class='paper-box'><div class='paper-box-image'><div><div class="badge">IROS 2025 Oral</div><div class="teaser-frame"><video class="paper-teaser" loop muted playsinline preload="none" data-src="images/rwor-teaser.mp4?v=20261208-fullgrid" poster="images/rwor-poster.webp?v=20261208-fullgrid" width="768" height="432" aria-label="RwoR: six downstream real-robot policy executions"></video></div><div class="cit-badge"><i class="fa fa-quote-right" aria-hidden="true"></i> <span class='show_paper_citations' data='cW-kkGwAAAAJ:_FxGoFyzp5QC'></span></div></div></div>
<div class='paper-box-text' markdown="1">

[RwoR: Generating Robot Demonstrations from Human Hand Collection for Policy Learning without Robot](https://arxiv.org/abs/2507.03930)

**Liang Heng**<sup>*</sup>, Xiaoqi Li<sup>*</sup>, Shangqing Mao, Jiaming Liu, Ruolin Liu, Jingli Wei, Yu-Kai Wang, Yueru Jia, Chenyang Gu, Rui Zhao, Shanghang Zhang, Hao Dong

[[arXiv]](https://arxiv.org/abs/2507.03930) [[Project]](https://rwor.github.io/)

<details class="cite-box" markdown="0"><summary>Cite (BibTeX)</summary><pre class="bibtex">@inproceedings{heng2025rwor,
  title={Rwor: Generating robot demonstrations from human hand collection for policy learning without robot},
  author={Heng, Liang and Li, Xiaoqi and Mao, Shangqing and Liu, Jiaming and Liu, Ruolin and Wei, Jingli and Wang, Yu-Kai and Jia, Yueru and Gu, Chenyang and Zhao, Rui and others},
  booktitle={2025 IEEE/RSJ International Conference on Intelligent Robots and Systems (IROS)},
  pages={13544--13551},
  year={2025},
  organization={IEEE}
}</pre><button class="copy-bib" onclick="copyBib(this)">Copy</button></details>
</div>
</div>

<div class='paper-box'><div class='paper-box-image'><div><div class="badge">CoRL 2025</div><div class="teaser-frame"><video class="paper-teaser" loop muted playsinline preload="none" data-src="images/3ds-vla-teaser.mp4?v=20261208-fullgrid" poster="images/3ds-vla-poster.webp?v=20261208-fullgrid" width="768" height="432" aria-label="3DS-VLA: six real-robot tasks including pouring, unplugging, drawer opening, stacking, watering, and tissue picking"></video></div><div class="cit-badge"><i class="fa fa-quote-right" aria-hidden="true"></i> <span class='show_paper_citations' data='cW-kkGwAAAAJ:YsMSGLbcyi4C'></span></div></div></div>
<div class='paper-box-text' markdown="1">

[3DS-VLA: A 3D Spatial-Aware Vision Language Action Model for Robust Multi-Task Manipulation](https://openreview.net/forum?id=dT45OMevL5)

Xiaoqi Li, **Liang Heng**, Jiaming Liu, Yan Shen, Chenyang Gu, Zhuoyang Liu, Hao Chen, Nuowei Han, Renrui Zhang, Hao Tang, Shanghang Zhang, Hao Dong

[[Paper]](https://openreview.net/forum?id=dT45OMevL5) [[Code]](https://github.com/clorislili/3ds-vla)

<details class="cite-box" markdown="0"><summary>Cite (BibTeX)</summary><pre class="bibtex">@inproceedings{li20253ds,
  title={3ds-vla: A 3d spatial-aware vision language action model for robust multi-task manipulation},
  author={Li, Xiaoqi and Heng, Liang and Liu, Jiaming and Shen, Yan and Gu, Chenyang and Liu, Zhuoyang and Chen, Hao and Han, Nuowei and Zhang, Renrui and Tang, Hao and others},
  booktitle={9th Annual Conference on Robot Learning}
}</pre><button class="copy-bib" onclick="copyBib(this)">Copy</button></details>
</div>
</div>

<div class='paper-box'><div class='paper-box-image'><div><div class="badge">ICLR 2027</div><div class="teaser-frame"><video class="paper-teaser" loop muted playsinline preload="none" data-src="images/psi01-teaser.mp4?v=20261208b" poster="images/psi01-poster.jpg" width="768" height="432" aria-label="Psi 0.1: five household tasks in one continuous humanoid demonstration at 8x speed"><a href="https://psi-lab.ai/Psi01/">Watch the demo on the project page.</a></video></div><noscript><a href="images/psi01-teaser.mp4">Play Psi 0.1 teaser</a></noscript></div></div>
<div class='paper-box-text' markdown="1">

[Ψ<sub>0.1</sub>: A Steerable Humanoid VLA Model for Long-Horizon Loco-Manipulation](https://arxiv.org/abs/2612.06431)

Hongyi Jing<sup>*</sup>, Jionghao Wang<sup>*</sup>, Songlin Wei<sup>*</sup>, Weiduo Yuan, **Liang Heng**, Haoyi Lin, Yunwan Fu, Junsoo Kim, Andrew Park, Xiawei Liu, Muchen Xu, Xin Li, Wenping Wang, Di Huang, Yue Wang

[[arXiv]](https://arxiv.org/abs/2612.06431) [[Project]](https://psi-lab.ai/Psi01/) [[Models]](https://huggingface.co/USC-PSI-Lab/psix-model/tree/main) [[Data]](https://huggingface.co/datasets/USC-PSI-Lab/psix-data)

<details class="cite-box" markdown="0"><summary>Cite (BibTeX)</summary><pre class="bibtex">@misc{jing2026psi01steerablehumanoidvla,
  title={${\Psi}_{0.1}$: A Steerable Humanoid VLA Model for Long-Horizon Loco-Manipulation},
  author={Hongyi Jing and Jionghao Wang and Songlin Wei and Weiduo Yuan and Liang Heng and Haoyi Lin and Yunwan Fu and Junsoo Kim and Andrew Park and Xiawei Liu and Muchen Xu and Xin Li and Wenping Wang and Di Huang and Yue Wang},
  year={2026},
  eprint={2612.06431},
  archivePrefix={arXiv},
  primaryClass={cs.RO},
  url={https://arxiv.org/abs/2612.06431}
}</pre><button class="copy-bib" onclick="copyBib(this)">Copy</button></details>
</div>
</div>

<div class='paper-box'><div class='paper-box-image'><div><div class="badge">Preprint</div><div class="teaser-frame"><video class="paper-teaser" loop muted playsinline preload="none" data-src="images/spatial-umi-dream-teaser.mp4?v=20261208-fullgrid" poster="images/spatial-umi-dream-poster.webp?v=20261208-fullgrid" width="768" height="432" aria-label="Spatial-UMI-Dream: six real-robot tasks in a compact two-column grid"></video></div></div></div>
<div class='paper-box-text' markdown="1">

[Spatial-UMI-Dream: Scaling World Action Models with Metric Geometry for UMI Manipulation](https://arxiv.org/abs/2611.07229)

Weiduo Yuan<sup>*</sup>, Ze Yuan<sup>*</sup>, Sihan Liu<sup>*</sup>, Jionghao Wang, **Liang Heng**, Zhenyu Zhao, Yue Wang

[[arXiv]](https://arxiv.org/abs/2611.07229) [[Project]](https://weiduoyuan.com/spatial-umi-dream/) [[Code]](https://github.com/Yewandou7/spatial_umi_dream) [[Benchmark]](https://github.com/ZeYuan06/RoboTwin-UMI)

<details class="cite-box" markdown="0"><summary>Cite (BibTeX)</summary><pre class="bibtex">@misc{yuan2026spatialumidreamscalingworldaction,
  title={Spatial-UMI-Dream: Scaling World Action Models with Metric Geometry for UMI Manipulation},
  author={Weiduo Yuan and Ze Yuan and Sihan Liu and Jionghao Wang and Liang Heng and Zhenyu Zhao and Yue Wang},
  year={2026},
  eprint={2611.07229},
  archivePrefix={arXiv},
  primaryClass={cs.RO},
  url={https://arxiv.org/abs/2611.07229}
}</pre><button class="copy-bib" onclick="copyBib(this)">Copy</button></details>
</div>
</div>

<div class='paper-box'><div class='paper-box-image'><div><div class="badge">CoRL 2026</div><div class="teaser-frame"><video class="paper-teaser" loop muted playsinline preload="none" data-src="images/simple-teaser.mp4?v=20261208-grid" poster="images/simple-poster.webp" width="768" height="432" aria-label="SIMPLE: four humanoid loco-manipulation scenes from the official project video"></video></div></div></div>
<div class='paper-box-text' markdown="1">

[SIMPLE: Simulation-Based Policy Learning and Evaluation for Humanoid Loco-manipulation](https://arxiv.org/abs/2606.08278)

Songlin Wei<sup>*</sup>, Zhenhao Ni<sup>*</sup>, Jie Liu<sup>*</sup>, Zhenyu Zhao<sup>*</sup>, Junjie Ye, Hongyi Jing, Junkai Xia, Xiawei Liu, Michael Leong, **Liang Heng**, Di Huang, Yue Wang

[[arXiv]](https://arxiv.org/abs/2606.08278) [[Project]](https://psi-lab.ai/SIMPLE/) [[Code]](https://github.com/physical-superintelligence-lab/SIMPLE)

<details class="cite-box" markdown="0"><summary>Cite (BibTeX)</summary><pre class="bibtex">@article{wei2026simple,
  title={SIMPLE: Simulation-Based Policy Learning and Evaluation for Humanoid Loco-manipulation},
  author={Wei, Songlin and Ni, Zhenhao and Liu, Jie and Zhao, Zhenyu and Ye, Junjie and Jing, Hongyi and Xia, Junkai and Liu, Xiawei and Leong, Michael and Heng, Liang and Huang, Di and Wang, Yue},
  journal={arXiv preprint arXiv:2606.08278},
  year={2026}
}</pre><button class="copy-bib" onclick="copyBib(this)">Copy</button></details>
</div>
</div>

<div class='paper-box'><div class='paper-box-image'><div><div class="badge">CVPR 2025</div><div class="teaser-frame"><video class="paper-teaser" loop muted playsinline preload="none" data-src="images/crayonrobo-teaser.mp4?v=20261208-fullgrid" poster="images/crayonrobo-poster.webp?v=20261208-fullgrid" width="768" height="432" aria-label="CrayonRobo: six robot executions for place, move, rotate, pick, push, and pull"></video></div><div class="cit-badge"><i class="fa fa-quote-right" aria-hidden="true"></i> <span class='show_paper_citations' data='cW-kkGwAAAAJ:9yKSN-GCB0IC'></span></div></div></div>
<div class='paper-box-text' markdown="1">

[CrayonRobo: Object-Centric Prompt-Driven Vision-Language-Action Model for Robotic Manipulation](https://www.arxiv.org/abs/2505.02166)

Xiaoqi Li, Lingyun Xu, Mingxu Zhang, Jiaming Liu, Yan Shen, Iaroslav Ponomarenko, Jiahui Xu, **Liang Heng**, Siyuan Huang, Shanghang Zhang, Hao Dong

[[arXiv]](https://www.arxiv.org/abs/2505.02166) [[Code]](https://github.com/clorislili/CrayonRobo)

<details class="cite-box" markdown="0"><summary>Cite (BibTeX)</summary><pre class="bibtex">@article{li2025crayonrobo,
  title={Crayonrobo: Object-centric prompt-driven vision-language-action model for robotic manipulation},
  author={Li, Xiaoqi and Xu, Lingyun and Zhang, Mingxu and Liu, Jiaming and Shen, Yan and Ponomarenko, Iaroslav and Xu, Jiahui and Heng, Liang and Huang, Siyuan and Zhang, Shanghang and others},
  journal={arXiv preprint arXiv:2505.02166},
  year={2025}
}</pre><button class="copy-bib" onclick="copyBib(this)">Copy</button></details>
</div>
</div>

<div class='paper-box'><div class='paper-box-image'><div><div class="badge">AAAI 2026</div><img src="images/mole-preview.webp" data-full="images/mole.png" alt="sym" width="800" height="282" loading="lazy" decoding="async"><div class="cit-badge"><i class="fa fa-quote-right" aria-hidden="true"></i> <span class='show_paper_citations' data='cW-kkGwAAAAJ:qjMakFHDy7sC'></span></div></div></div>
<div class='paper-box-text' markdown="1">

[MoLe-VLA: Dynamic Layer-skipping Vision Language Action Model via Mixture-of-Layers for Efficient Robot Manipulation](https://arxiv.org/abs/2503.20384)

Rongyu Zhang<sup>*</sup>, Menghang Dong<sup>*</sup>, Yuan Zhang, **Liang Heng**, Xiaowei Chi, Gaole Dai, Li Du, Dan Wang, Yuan Du, Shanghang Zhang

[[arXiv]](https://arxiv.org/abs/2503.20384) [[Project]](https://sites.google.com/view/mole-vla) [[Code]](https://github.com/RoyZry98/MoLe-VLA-Pytorch)

<details class="cite-box" markdown="0"><summary>Cite (BibTeX)</summary><pre class="bibtex">@inproceedings{zhang2026mole,
  title={Mole-vla: Dynamic layer-skipping vision language action model via mixture-of-layers for efficient robot manipulation},
  author={Zhang, Rongyu and Dong, Menghang and Zhang, Yuan and Heng, Liang and Chi, Xiaowei and Dai, Gaole and Du, Li and Wang, Dan and Du, Yuan and Zhang, Shanghang},
  booktitle={Proceedings of the AAAI Conference on Artificial Intelligence},
  volume={40},
  number={22},
  pages={18764--18772},
  year={2026}
}</pre><button class="copy-bib" onclick="copyBib(this)">Copy</button></details>
</div>
</div>

<div class='paper-box'><div class='paper-box-image'><div><div class="badge">ICRA 2025</div><img src="images/icra2025-3dwg-preview.webp" data-full="images/icra2025-3dwg.png" alt="sym" width="800" height="350" loading="lazy" decoding="async"><div class="cit-badge"><i class="fa fa-quote-right" aria-hidden="true"></i> <span class='show_paper_citations' data='cW-kkGwAAAAJ:2osOgNQ5qMEC'></span></div></div></div>
<div class='paper-box-text' markdown="1">

[3DWG: 3D Weakly Supervised Visual Grounding via Category and Instance-Level Alignment](https://www.arxiv.org/abs/2505.01809)

Xiaoqi Li, Jiaming Liu, Nuowei Han, **Liang Heng**, Yandong Guo, Hao Dong, Yang Liu

[[arXiv]](https://www.arxiv.org/abs/2505.01809)

<details class="cite-box" markdown="0"><summary>Cite (BibTeX)</summary><pre class="bibtex">@inproceedings{li20253dwg,
  title={3dwg: 3d weakly supervised visual grounding via category and instance-level alignment},
  author={Li, Xiaoqi and Liu, Jiaming and Han, Nuowei and Heng, Liang and Guo, Yandong and Dong, Hao and Liu, Yang},
  booktitle={2025 IEEE International Conference on Robotics and Automation (ICRA)},
  pages={12766--12773},
  year={2025},
  organization={IEEE}
}</pre><button class="copy-bib" onclick="copyBib(this)">Copy</button></details>
</div>
</div>

<div class='paper-box'><div class='paper-box-image'><div><div class="badge">Preprint</div><img src="images/sc-vla-preview.webp" data-full="images/sc-vla.png" alt="sym" width="800" height="292" loading="lazy" decoding="async"><div class="cit-badge"><i class="fa fa-quote-right" aria-hidden="true"></i> <span class='show_paper_citations' data='cW-kkGwAAAAJ:Tyk-4Ss8FVUC'></span></div></div></div>
<div class='paper-box-text' markdown="1">

[A Self-Correcting Vision-Language-Action Model for Fast and Slow System Manipulation](https://arxiv.org/abs/2405.17418)

Chenxuan Li<sup>*</sup>, Jiaming Liu<sup>*</sup>, Guanqun Wang<sup>*</sup>, Xiaoqi Li, Sixiang Chen, **Liang Heng**, Chuyan Xiong, Jiaxin Ge, Renrui Zhang, Kaichen Zhou, Shanghang Zhang

[[arXiv]](https://arxiv.org/abs/2405.17418)

<details class="cite-box" markdown="0"><summary>Cite (BibTeX)</summary><pre class="bibtex">@article{li2024self,
  title={A Self-Correcting Vision-Language-Action Model for Fast and Slow System Manipulation},
  author={Li, Chenxuan and Liu, Jiaming and Wang, Guanqun and Li, Xiaoqi and Chen, Sixiang and Heng, Liang and Xiong, Chuyan and Ge, Jiaxin and Zhang, Renrui and Zhou, Kaichen and others},
  journal={arXiv preprint arXiv:2405.17418},
  year={2024}
}</pre><button class="copy-bib" onclick="copyBib(this)">Copy</button></details>
</div>
</div>

# 🎖 Honors and Awards
- *2026* SenseTime Scholarship (30 undergraduates nationwide).
- *2026* Huanyu Exploration Award, Yuanpei College, Peking University.
- *2026* Academic Star of Hope, Yuanpei College, Peking University.
- *2025* Yuanpei Young Scholar, Peking University.
- *2023* Freshman Scholarship, Peking University.
- *2022* Gold Medal, National High School Biology Olympiad (China).

# 📖 Educations
- *2023.09 - 2027.06 (expected)*, B.S. in Intelligence Science and Technology, Yuanpei College, Peking University, China.
- *2026.01 - 2026.08*, Visiting Undergraduate, Berkeley Global Access Program, University of California, Berkeley, USA.

# 💻 Internships
- *2026.09 - Present*, Research Intern, [Wuji](https://wuji.tech/), Shenzhen, China.
- *2025.11 - 2026.07*, Research Intern, [WorldEngine AI](https://world-engine.ai/), Shenzhen, China & Los Angeles, USA.
- *2025.03 - 2025.08*, Research Intern, [Sharpa](https://www.sharpa.com/), Shanghai, China.
- *2024.07 - 2025.03*, Research Intern, PKU-Agibot Joint Lab, Beijing, China.

# 📄 Research Experiences
- *2026.09 - Present*, Research Intern at [Wuji Technology](https://wuji.tech/), Shenzhen, China.
- *2026.07 - 2026.09*, Research Intern at the [LeCAR Lab](https://lecar-lab.github.io/), Carnegie Mellon University, advised by Prof. [Guanya Shi](https://www.gshi.me/).
- *2025.11 - 2026.07*, Research Intern at the Physical Superintelligence (PSI) Lab, USC & [WorldEngine AI](https://world-engine.ai/), advised by Prof. [Yue Wang](https://yuewang.xyz/).
- *2025.03 - 2025.08*, working as a research intern at [Sharpa](https://www.sharpa.com/), collaborating with Prof. [Pieter Abbeel](https://people.eecs.berkeley.edu/~pabbeel/) and Prof. [Jitendra Malik](https://people.eecs.berkeley.edu/~malik/).
- *2024.07 - 2025.03*, working as a research intern at the PKU-Agibot Joint Lab, advised by Prof. [Hao Dong](https://zsdonghao.github.io/).

<br>

<div style="text-align: center; margin-top: 2.5em;">
  <p style="font-size: .85em; color: inherit; margin-bottom: 1em;">
    <span id="busuanzi_container_site_pv">👁️ Total visits: <span id="busuanzi_value_site_pv">···</span></span>
    &nbsp;|&nbsp;
    <span id="busuanzi_container_site_uv">Visitors: <span id="busuanzi_value_site_uv">···</span></span>
  </p>
  <script async src="https://cn.vercount.one/js"></script>
</div>
