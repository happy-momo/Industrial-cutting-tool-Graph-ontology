# 受控词表 / Controlled Vocabularies


**5 棵分类树，共 146 个概念。**

> **本文档由 `vocabulary/*.ttl` 自动生成**（`python -m scripts.generate_vocab_doc`），请勿手改。新增概念或别名请修改 TTL 源文件后重新生成。概念总数与 SKOS 合法性由 `python -m scripts.validate_skos` 校验。

## 刀具类 / Cutting tools

Scheme IRI: `https://example.org/cutting-tool/vocabulary/tool#scheme`

<details open>
<summary>树状视图（点击折叠/展开）</summary>

- **普通车削刀具 / General turning tools** — 别名: 车削刀具
  - **车削刀杆**
    - **外圆车削刀杆**
    - **内孔车削刀杆**
  - **车削刀片** — 别名: 可转位车削刀片
    - **硬质合金刀片**
    - **金属陶瓷刀片**
    - **PCBN/PCD刀片**
- **孔加工刀具 / Hole-making tools**
  - **可转位钻头**
    - **可转位钻头刀杆**
    - **可转位钻头刀片**
  - **整体钻头**
- **铣削刀具 / Milling tools**
  - **可转位铣削刀具**
    - **面铣刀具**
    - **高进给铣削刀具**
    - **可转位铣削刀杆**
    - **可转位铣削刀片**
    - **仿形铣刀具**
    - **槽铣刀具**
    - **方肩铣刀具**
  - **整体铣刀** — 别名: 整体硬质合金铣刀
    > 别名来源：山特维克(Sandvik)样书本称整体铣刀为整体硬质合金铣刀；对齐到规范概念 solid-milling(整体铣刀)。
- **切断切槽刀具 / Parting and grooving tools**
  - **切断切槽刀杆**
    - **外圆刀杆**
    - **端面刀杆**
    - **内孔刀杆**
  - **切断切槽刀片**
- **螺纹加工刀具 / Threading tools**
  - **螺纹加工刀杆**
    - **外圆螺纹刀杆**
    - **内孔螺纹刀杆**
  - **螺纹加工刀片**

</details>

<details>
<summary>完整清单（含 IRI、全部标签与溯源）</summary>

| 概念 | prefLabel | altLabel | scopeNote | IRI |
| --- | --- | --- | --- | --- |
| | 硬质合金刀片 |  |  | `https://example.org/cutting-tool/vocabulary/tool#carbide-insert` |
| | 金属陶瓷刀片 |  |  | `https://example.org/cutting-tool/vocabulary/tool#cermet-insert` |
| | 外圆刀杆 |  |  | `https://example.org/cutting-tool/vocabulary/tool#external-grooving-holder` |
| | 外圆螺纹刀杆 |  |  | `https://example.org/cutting-tool/vocabulary/tool#external-threading-holder` |
| | 外圆车削刀杆 |  |  | `https://example.org/cutting-tool/vocabulary/tool#external-turning-holder` |
| | 端面刀杆 |  |  | `https://example.org/cutting-tool/vocabulary/tool#face-grooving-holder` |
| | 面铣刀具 |  |  | `https://example.org/cutting-tool/vocabulary/tool#face-milling-tool` |
| | 普通车削刀具 / General turning tools | 车削刀具 |  | `https://example.org/cutting-tool/vocabulary/tool#general-turning` |
| | 高进给铣削刀具 |  |  | `https://example.org/cutting-tool/vocabulary/tool#high-feed-milling-tool` |
| | 孔加工刀具 / Hole-making tools |  |  | `https://example.org/cutting-tool/vocabulary/tool#hole-making` |
| | 可转位钻头 |  |  | `https://example.org/cutting-tool/vocabulary/tool#indexable-drill` |
| | 可转位钻头刀杆 |  |  | `https://example.org/cutting-tool/vocabulary/tool#indexable-drill-holder` |
| | 可转位钻头刀片 |  |  | `https://example.org/cutting-tool/vocabulary/tool#indexable-drill-insert` |
| | 可转位铣削刀具 |  |  | `https://example.org/cutting-tool/vocabulary/tool#indexable-milling` |
| | 可转位铣削刀杆 |  |  | `https://example.org/cutting-tool/vocabulary/tool#indexable-milling-holder` |
| | 可转位铣削刀片 |  |  | `https://example.org/cutting-tool/vocabulary/tool#indexable-milling-insert` |
| | 内孔刀杆 |  |  | `https://example.org/cutting-tool/vocabulary/tool#internal-grooving-holder` |
| | 内孔螺纹刀杆 |  |  | `https://example.org/cutting-tool/vocabulary/tool#internal-threading-holder` |
| | 内孔车削刀杆 |  |  | `https://example.org/cutting-tool/vocabulary/tool#internal-turning-holder` |
| | 铣削刀具 / Milling tools |  |  | `https://example.org/cutting-tool/vocabulary/tool#milling` |
| | 切断切槽刀具 / Parting and grooving tools |  |  | `https://example.org/cutting-tool/vocabulary/tool#parting-grooving` |
| | 切断切槽刀杆 |  |  | `https://example.org/cutting-tool/vocabulary/tool#parting-grooving-holder` |
| | 切断切槽刀片 |  |  | `https://example.org/cutting-tool/vocabulary/tool#parting-grooving-insert` |
| | PCBN/PCD刀片 |  |  | `https://example.org/cutting-tool/vocabulary/tool#pcbn-pcd-insert` |
| | 仿形铣刀具 |  |  | `https://example.org/cutting-tool/vocabulary/tool#profile-milling-tool` |
| | 槽铣刀具 |  |  | `https://example.org/cutting-tool/vocabulary/tool#slot-milling-tool` |
| | 整体钻头 |  |  | `https://example.org/cutting-tool/vocabulary/tool#solid-drill` |
| | 整体铣刀 | 整体硬质合金铣刀 | 别名来源：山特维克(Sandvik)样书本称整体铣刀为整体硬质合金铣刀；对齐到规范概念 solid-milling(整体铣刀)。 | `https://example.org/cutting-tool/vocabulary/tool#solid-milling` |
| | 方肩铣刀具 |  |  | `https://example.org/cutting-tool/vocabulary/tool#square-shoulder-milling-tool` |
| | 螺纹加工刀具 / Threading tools |  |  | `https://example.org/cutting-tool/vocabulary/tool#threading` |
| | 螺纹加工刀杆 |  |  | `https://example.org/cutting-tool/vocabulary/tool#threading-holder` |
| | 螺纹加工刀片 |  |  | `https://example.org/cutting-tool/vocabulary/tool#threading-insert` |
| | 车削刀杆 |  |  | `https://example.org/cutting-tool/vocabulary/tool#turning-holder` |
| | 车削刀片 | 可转位车削刀片 |  | `https://example.org/cutting-tool/vocabulary/tool#turning-insert` |

</details>

## 加工方式 / Machining processes

Scheme IRI: `https://example.org/cutting-tool/vocabulary/process#scheme`

<details open>
<summary>树状视图（点击折叠/展开）</summary>

- **连续切削** — 别名: 连续
- **精加工**
- **孔加工 / Drilling** — 别名: 钻削
  > 别名来源：京瓷样书本将孔加工单列并称钻削；与 milling 的别名共同体现厂商命名分歧，归一化时需按加工方式判别。
- **断续切削** — 别名: 断续
- **铣削加工 / Milling** — 别名: 钻削; 铣削
  > 别名来源：三菱样书本将钻削(孔加工)归入铣削范畴；为跨厂商对齐作为本概念的习称保留，解析时注意与 hole-making 歧义。
  - **倒角铣削**
  - **平面铣削**
  - **螺旋铣削**
  - **快进给铣削**
  - **仿形铣削**
  - **侧铣**
  - **槽铣削**
  - **方肩铣削**
  - **摆线铣削**
- **切断切槽加工** — 别名: 切断切槽
  - **切槽加工** — 别名: 切槽
  - **切断加工** — 别名: 切断
  - **仿形/车削加工** — 别名: 仿形车削
- **粗加工**
- **半精加工**
- **螺纹加工**
  - **BSPT螺纹**
  - **外螺纹加工**
  - **通用螺纹**
  - **内螺纹加工**
  - **公制螺纹**
  - **NPT螺纹**
  - **圆螺纹**
  - **UN螺纹**
  - **惠氏螺纹**
- **普通车削加工 / Turning** — 别名: ISO车削; 普通车削; 车削
  > 别名来源：山高(Seco)样书本将普通车削标注为 ISO车削；本词表将该厂商命名对齐到规范概念 turning。对齐决策见 ai设计.docx 加工方式章。
  - **外圆加工** — 别名: 外圆车削
  - **内孔加工** — 别名: 内孔车削

</details>

<details>
<summary>完整清单（含 IRI、全部标签与溯源）</summary>

| 概念 | prefLabel | altLabel | scopeNote | IRI |
| --- | --- | --- | --- | --- |
| | BSPT螺纹 |  |  | `https://example.org/cutting-tool/vocabulary/process#bspt-thread` |
| | 倒角铣削 |  |  | `https://example.org/cutting-tool/vocabulary/process#chamfer-milling` |
| | 连续切削 | 连续 |  | `https://example.org/cutting-tool/vocabulary/process#continuous-cutting` |
| | 外螺纹加工 |  |  | `https://example.org/cutting-tool/vocabulary/process#external-threading` |
| | 外圆加工 | 外圆车削 |  | `https://example.org/cutting-tool/vocabulary/process#external-turning` |
| | 平面铣削 |  |  | `https://example.org/cutting-tool/vocabulary/process#face-milling` |
| | 精加工 |  |  | `https://example.org/cutting-tool/vocabulary/process#finishing-operation` |
| | 通用螺纹 |  |  | `https://example.org/cutting-tool/vocabulary/process#general-thread` |
| | 切槽加工 | 切槽 |  | `https://example.org/cutting-tool/vocabulary/process#grooving` |
| | 螺旋铣削 |  |  | `https://example.org/cutting-tool/vocabulary/process#helical-milling` |
| | 快进给铣削 |  |  | `https://example.org/cutting-tool/vocabulary/process#high-feed` |
| | 孔加工 / Drilling | 钻削 | 别名来源：京瓷样书本将孔加工单列并称钻削；与 milling 的别名共同体现厂商命名分歧，归一化时需按加工方式判别。 | `https://example.org/cutting-tool/vocabulary/process#hole-making` |
| | 内螺纹加工 |  |  | `https://example.org/cutting-tool/vocabulary/process#internal-threading` |
| | 内孔加工 | 内孔车削 |  | `https://example.org/cutting-tool/vocabulary/process#internal-turning` |
| | 断续切削 | 断续 |  | `https://example.org/cutting-tool/vocabulary/process#interrupted-cutting` |
| | 公制螺纹 |  |  | `https://example.org/cutting-tool/vocabulary/process#metric-thread` |
| | 铣削加工 / Milling | 钻削; 铣削 | 别名来源：三菱样书本将钻削(孔加工)归入铣削范畴；为跨厂商对齐作为本概念的习称保留，解析时注意与 hole-making 歧义。 | `https://example.org/cutting-tool/vocabulary/process#milling` |
| | NPT螺纹 |  |  | `https://example.org/cutting-tool/vocabulary/process#npt-thread` |
| | 切断加工 | 切断 |  | `https://example.org/cutting-tool/vocabulary/process#parting` |
| | 切断切槽加工 | 切断切槽 |  | `https://example.org/cutting-tool/vocabulary/process#parting-grooving` |
| | 仿形铣削 |  |  | `https://example.org/cutting-tool/vocabulary/process#profile-milling` |
| | 仿形/车削加工 | 仿形车削 |  | `https://example.org/cutting-tool/vocabulary/process#profiling-turning` |
| | 粗加工 |  |  | `https://example.org/cutting-tool/vocabulary/process#roughing-operation` |
| | 圆螺纹 |  |  | `https://example.org/cutting-tool/vocabulary/process#round-thread` |
| | 半精加工 |  |  | `https://example.org/cutting-tool/vocabulary/process#semi-finishing-operation` |
| | 侧铣 |  |  | `https://example.org/cutting-tool/vocabulary/process#side-milling` |
| | 槽铣削 |  |  | `https://example.org/cutting-tool/vocabulary/process#slot-milling` |
| | 方肩铣削 |  |  | `https://example.org/cutting-tool/vocabulary/process#square-shoulder-milling` |
| | 螺纹加工 |  |  | `https://example.org/cutting-tool/vocabulary/process#threading` |
| | 摆线铣削 |  |  | `https://example.org/cutting-tool/vocabulary/process#trochoidal-milling` |
| | 普通车削加工 / Turning | ISO车削; 普通车削; 车削 | 别名来源：山高(Seco)样书本将普通车削标注为 ISO车削；本词表将该厂商命名对齐到规范概念 turning。对齐决策见 ai设计.docx 加工方式章。 | `https://example.org/cutting-tool/vocabulary/process#turning` |
| | UN螺纹 |  |  | `https://example.org/cutting-tool/vocabulary/process#un-thread` |
| | 惠氏螺纹 |  |  | `https://example.org/cutting-tool/vocabulary/process#whitworth-thread` |

</details>

## 工件材料 / Workpiece materials

Scheme IRI: `https://example.org/cutting-tool/vocabulary/material#scheme`

<details open>
<summary>树状视图（点击折叠/展开）</summary>

- **刀片材料**
  - **硬质合金**
  - **陶瓷**
  - **金属陶瓷** — 别名: 金属陶瓷
    > 别名来源：厂商样书本以金属陶瓷指称金属陶瓷刀片材质；对齐到规范概念 cermet(金属陶瓷)。
    - **CVD金属陶瓷**
    - **PVD金属陶瓷**
    - **无涂层金属陶瓷**
  - **涂层硬质合金** — 别名: 涂层
    > 别名来源：厂商样书本将涂层硬质合金简称为涂层；对齐到规范概念 coated-carbide(涂层硬质合金)。
    - **CVD涂层硬质合金** — 别名: CVD涂层
    - **PVD涂层硬质合金** — 别名: PVD涂层
  - **涂层金属陶瓷**
  - **PCBN/PCD**
- **加工材料**
  - **H类材料 / H (hardened)**
    - **冷硬铸铁**
    - **淬硬钢**
    - **高硬度材料**
  - **K类材料 / K (cast iron)** — 别名: 铸铁
    - **合金铸铁**
    - **灰铸铁**
    - **灰口铸铁**
    - **可锻铸铁**
    - **球磨铸铁**
  - **M类材料 / M (stainless steel)**
    - **奥氏体**
    - **铁素体**
    - **马氏体**
    - **不锈钢**
  - **N类材料 / N (non-ferrous)**
    - **铝合金** — 别名: 铝
    - **黄铜**
    - **青铜**
    - **钢合金**
    - **石墨**
    - **硬质合金**
    - **塑料**
    - **木制**
  - **P类材料 / P (steel)** — 别名: 钢
    - **合金钢**
    - **碳钢**
    - **铸钢**
    - **软钢**
  - **S类材料 / S (heat-resistant)**
    - **高温合金**
    - **粉末冶金**
    - **钛合金**

</details>

<details>
<summary>完整清单（含 IRI、全部标签与溯源）</summary>

| 概念 | prefLabel | altLabel | scopeNote | IRI |
| --- | --- | --- | --- | --- |
| | H类材料 / H (hardened) |  |  | `https://example.org/cutting-tool/vocabulary/material#H` |
| | K类材料 / K (cast iron) | 铸铁 |  | `https://example.org/cutting-tool/vocabulary/material#K` |
| | M类材料 / M (stainless steel) |  |  | `https://example.org/cutting-tool/vocabulary/material#M` |
| | N类材料 / N (non-ferrous) |  |  | `https://example.org/cutting-tool/vocabulary/material#N` |
| | P类材料 / P (steel) | 钢 |  | `https://example.org/cutting-tool/vocabulary/material#P` |
| | S类材料 / S (heat-resistant) |  |  | `https://example.org/cutting-tool/vocabulary/material#S` |
| | 合金铸铁 |  |  | `https://example.org/cutting-tool/vocabulary/material#alloy-iron` |
| | 合金钢 |  |  | `https://example.org/cutting-tool/vocabulary/material#alloy-steel` |
| | 铝合金 | 铝 |  | `https://example.org/cutting-tool/vocabulary/material#aluminium-alloy` |
| | 奥氏体 |  |  | `https://example.org/cutting-tool/vocabulary/material#austenitic` |
| | 黄铜 |  |  | `https://example.org/cutting-tool/vocabulary/material#brass` |
| | 青铜 |  |  | `https://example.org/cutting-tool/vocabulary/material#bronze` |
| | 硬质合金 |  |  | `https://example.org/cutting-tool/vocabulary/material#carbide` |
| | 碳钢 |  |  | `https://example.org/cutting-tool/vocabulary/material#carbon-steel` |
| | 铸钢 |  |  | `https://example.org/cutting-tool/vocabulary/material#cast-steel` |
| | 陶瓷 |  |  | `https://example.org/cutting-tool/vocabulary/material#ceramic` |
| | 金属陶瓷 | 金属陶瓷 | 别名来源：厂商样书本以金属陶瓷指称金属陶瓷刀片材质；对齐到规范概念 cermet(金属陶瓷)。 | `https://example.org/cutting-tool/vocabulary/material#cermet` |
| | 冷硬铸铁 |  |  | `https://example.org/cutting-tool/vocabulary/material#chilled-iron` |
| | 涂层硬质合金 | 涂层 | 别名来源：厂商样书本将涂层硬质合金简称为涂层；对齐到规范概念 coated-carbide(涂层硬质合金)。 | `https://example.org/cutting-tool/vocabulary/material#coated-carbide` |
| | 涂层金属陶瓷 |  |  | `https://example.org/cutting-tool/vocabulary/material#coated-metallic-ceramic` |
| | 钢合金 |  |  | `https://example.org/cutting-tool/vocabulary/material#copper-alloy` |
| | CVD金属陶瓷 |  |  | `https://example.org/cutting-tool/vocabulary/material#cvd-cermet` |
| | CVD涂层硬质合金 | CVD涂层 |  | `https://example.org/cutting-tool/vocabulary/material#cvd-coated-carbide` |
| | 铁素体 |  |  | `https://example.org/cutting-tool/vocabulary/material#ferritic` |
| | 石墨 |  |  | `https://example.org/cutting-tool/vocabulary/material#graphite` |
| | 灰铸铁 |  |  | `https://example.org/cutting-tool/vocabulary/material#grey-cast-iron` |
| | 灰口铸铁 |  |  | `https://example.org/cutting-tool/vocabulary/material#grey-iron` |
| | 硬质合金 |  |  | `https://example.org/cutting-tool/vocabulary/material#hard-alloy` |
| | 淬硬钢 |  |  | `https://example.org/cutting-tool/vocabulary/material#hardened-steel` |
| | 高温合金 |  |  | `https://example.org/cutting-tool/vocabulary/material#heat-resistant-alloy` |
| | 高硬度材料 |  |  | `https://example.org/cutting-tool/vocabulary/material#high-hardness` |
| | 刀片材料 |  |  | `https://example.org/cutting-tool/vocabulary/material#insert-material` |
| | 可锻铸铁 |  |  | `https://example.org/cutting-tool/vocabulary/material#malleable-iron` |
| | 马氏体 |  |  | `https://example.org/cutting-tool/vocabulary/material#martensitic` |
| | 软钢 |  |  | `https://example.org/cutting-tool/vocabulary/material#mild-steel` |
| | 球磨铸铁 |  |  | `https://example.org/cutting-tool/vocabulary/material#nodular-iron` |
| | PCBN/PCD |  |  | `https://example.org/cutting-tool/vocabulary/material#pcbn-pcd` |
| | 塑料 |  |  | `https://example.org/cutting-tool/vocabulary/material#plastic` |
| | 粉末冶金 |  |  | `https://example.org/cutting-tool/vocabulary/material#powder-metallurgy` |
| | PVD金属陶瓷 |  |  | `https://example.org/cutting-tool/vocabulary/material#pvd-cermet` |
| | PVD涂层硬质合金 | PVD涂层 |  | `https://example.org/cutting-tool/vocabulary/material#pvd-coated-carbide` |
| | 不锈钢 |  |  | `https://example.org/cutting-tool/vocabulary/material#stainless-steel` |
| | 钛合金 |  |  | `https://example.org/cutting-tool/vocabulary/material#titanium-alloy` |
| | 无涂层金属陶瓷 |  |  | `https://example.org/cutting-tool/vocabulary/material#uncoated-cermet` |
| | 木制 |  |  | `https://example.org/cutting-tool/vocabulary/material#wood` |
| | 加工材料 |  |  | `https://example.org/cutting-tool/vocabulary/material#workpiece-material` |

</details>

## 厂商 / Manufacturers

Scheme IRI: `https://example.org/cutting-tool/vocabulary/manufacturer#scheme`

<details open>
<summary>树状视图（点击折叠/展开）</summary>

- **国产厂家**
  - **厦门金鹭 / 厦门金鹭特种合金有限公司**
    - **孔加工产品**
      - **可转位钻头**
      - **整体硬质合金钻头** — 别名: 整硬钻头
        > 别名：整硬钻头为孔加工产品线约定习称，对应 tool 词表 solid-drill(整体钻头)。
    - **铣削产品**
      - **可转位铣削刀具**
      - **整体硬质合金铣刀**
    - **切断切槽产品**
      - **切断切槽刀杆**
      - **切断切槽刀片**
    - **螺纹加工产品**
      - **螺纹刀杆**
      - **螺纹刀片**
    - **普通车削产品**
      - **车削刀杆**
      - **车削刀片** — 别名: 车削刀片
        > 别名：车削刀片为车削产品线约定习称，对应 tool 词表 turning-insert(车削刀片)。
  - **株洲钻石 / 株洲钻石切削刀具股份有限公司**
- **欧美厂家**
  - **山特维克 / Sandvik**
  - **山高 / Seco**
- **日本厂家**
  - **京瓷 / 京瓷集团**
  - **三菱 / 三菱综合材料**

</details>

<details>
<summary>完整清单（含 IRI、全部标签与溯源）</summary>

| 概念 | prefLabel | altLabel | scopeNote | IRI |
| --- | --- | --- | --- | --- |
| | 国产厂家 |  |  | `https://example.org/cutting-tool/vocabulary/manufacturer#domestic` |
| | 欧美厂家 |  |  | `https://example.org/cutting-tool/vocabulary/manufacturer#european-american` |
| | 孔加工产品 |  |  | `https://example.org/cutting-tool/vocabulary/manufacturer#hole-making-products` |
| | 可转位钻头 |  |  | `https://example.org/cutting-tool/vocabulary/manufacturer#indexable-drill-product` |
| | 可转位铣削刀具 |  |  | `https://example.org/cutting-tool/vocabulary/manufacturer#indexable-milling-product` |
| | 日本厂家 |  |  | `https://example.org/cutting-tool/vocabulary/manufacturer#japanese` |
| | 京瓷 / 京瓷集团 |  |  | `https://example.org/cutting-tool/vocabulary/manufacturer#kyocera` |
| | 铣削产品 |  |  | `https://example.org/cutting-tool/vocabulary/manufacturer#milling-products` |
| | 三菱 / 三菱综合材料 |  |  | `https://example.org/cutting-tool/vocabulary/manufacturer#mitsubishi` |
| | 切断切槽产品 |  |  | `https://example.org/cutting-tool/vocabulary/manufacturer#parting-grooving-products` |
| | 切断切槽刀杆 |  |  | `https://example.org/cutting-tool/vocabulary/manufacturer#parting-holder-product` |
| | 切断切槽刀片 |  |  | `https://example.org/cutting-tool/vocabulary/manufacturer#parting-insert-product` |
| | 山特维克 / Sandvik |  |  | `https://example.org/cutting-tool/vocabulary/manufacturer#sandvik` |
| | 山高 / Seco |  |  | `https://example.org/cutting-tool/vocabulary/manufacturer#seco` |
| | 整体硬质合金钻头 | 整硬钻头 | 别名：整硬钻头为孔加工产品线约定习称，对应 tool 词表 solid-drill(整体钻头)。 | `https://example.org/cutting-tool/vocabulary/manufacturer#solid-carbide-drill-product` |
| | 整体硬质合金铣刀 |  |  | `https://example.org/cutting-tool/vocabulary/manufacturer#solid-carbide-mill-product` |
| | 螺纹刀杆 |  |  | `https://example.org/cutting-tool/vocabulary/manufacturer#threading-holder-product` |
| | 螺纹刀片 |  |  | `https://example.org/cutting-tool/vocabulary/manufacturer#threading-insert-product` |
| | 螺纹加工产品 |  |  | `https://example.org/cutting-tool/vocabulary/manufacturer#threading-products` |
| | 车削刀杆 |  |  | `https://example.org/cutting-tool/vocabulary/manufacturer#turning-holder-product` |
| | 车削刀片 | 车削刀片 | 别名：车削刀片为车削产品线约定习称，对应 tool 词表 turning-insert(车削刀片)。 | `https://example.org/cutting-tool/vocabulary/manufacturer#turning-insert-product` |
| | 普通车削产品 |  |  | `https://example.org/cutting-tool/vocabulary/manufacturer#turning-products` |
| | 厦门金鹭 / 厦门金鹭特种合金有限公司 |  |  | `https://example.org/cutting-tool/vocabulary/manufacturer#xiamen-golden-egret` |
| | 株洲钻石 / 株洲钻石切削刀具股份有限公司 |  |  | `https://example.org/cutting-tool/vocabulary/manufacturer#zhuzhou-cemented-carbide` |

</details>

## 切削参数 / Cutting parameters

Scheme IRI: `https://example.org/cutting-tool/vocabulary/cutting-param#scheme`

<details open>
<summary>树状视图（点击折叠/展开）</summary>

- **孔加工切削参数**
  - **切削速度**
  - **切削深度**
  - **进给量**
- **铣削切削参数**
  - **切削速度**
  - **进给量**
- **车削切削参数**
  - **切削速度**
  - **切削深度**
  - **进给量**
  - **普通车削切削参数**
  - **切断切槽切削参数**
  - **螺纹加工切削参数**

</details>

<details>
<summary>完整清单（含 IRI、全部标签与溯源）</summary>

| 概念 | prefLabel | altLabel | scopeNote | IRI |
| --- | --- | --- | --- | --- |
| | 切削速度 |  |  | `https://example.org/cutting-tool/vocabulary/cutting-param#cutting-speed` |
| | 切削深度 |  |  | `https://example.org/cutting-tool/vocabulary/cutting-param#depth-of-cut` |
| | 进给量 |  |  | `https://example.org/cutting-tool/vocabulary/cutting-param#feed-rate` |
| | 普通车削切削参数 |  |  | `https://example.org/cutting-tool/vocabulary/cutting-param#general-turning-parameter` |
| | 孔加工切削参数 |  |  | `https://example.org/cutting-tool/vocabulary/cutting-param#hole-making-parameter` |
| | 铣削切削参数 |  |  | `https://example.org/cutting-tool/vocabulary/cutting-param#milling-parameter` |
| | 切断切槽切削参数 |  |  | `https://example.org/cutting-tool/vocabulary/cutting-param#parting-grooving-parameter` |
| | 螺纹加工切削参数 |  |  | `https://example.org/cutting-tool/vocabulary/cutting-param#threading-parameter` |
| | 车削切削参数 |  |  | `https://example.org/cutting-tool/vocabulary/cutting-param#turning-parameter` |

</details>
