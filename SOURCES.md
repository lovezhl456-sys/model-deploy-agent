# 来源与验证边界

## 许可证

本仓库原创说明和工具采用 [Apache-2.0](LICENSE)。每张卡的上游链接及清单记录了所引用的仓库、提交和具体文件。权重、训练衍生物、外部程序、第三方依赖及用户另备的适配层仍按各自许可处理。确认目标用途、地域和再分发条件后再取件。上游未标明许可证时停止自动授权判断，不把可下载推断为可再分发。

- Fish 相关参考实现与权重参见 [Fish Audio Community License v1.1](https://github.com/fishaudio/fish-realtime/blob/062d240559d4446204c5b88ef2ceecc5de17580b/LICENSE) 和 [Thinker 源模型](https://huggingface.co/fishaudio/realtime1-mini-thinker/tree/ef956067ef3ec89fc59d9391719b5472854d8a59)。商用及分发前另核适用条款。使用 GGUF 转换版也要检查原模型要求。
- [AmphionLive 模型](https://huggingface.co/AmphionLive/AmphionLive-1.0-9B-MLX-4bit/tree/594bd47df9722fd6fc21a2b69cfcace885d8dbc2)附带 LICENSE、NOTICE、NOTICE-BASE.txt 和编码器等组件说明。另核 [Kokoro](https://huggingface.co/mlx-community/Kokoro-82M-bf16/tree/a71e4d38b236d968966a2002c4c895dbd12b1c3c) 的音色范围。合成和复刻须有对应材料的使用授权。
- 其他模型按各卡片链接核对原作者、转换者和基础模型。粤语与通用识别的区别见[上游说明](https://github.com/k2-fsa/sherpa/blob/master/docs/source/onnx/sense-voice/pretrained.rst)。部署脚本不代表模型提供方的背书。

## 验证范围

2026-12-21 初次整理，共 16 个来源清单、252 个文件，按路径去重约 55.83 GiB。CosyVoice3 的语音分词器与主模型在同一卡；AmphionLive 复用 Kokoro。各目标容量不可直接相加。单个目录按锁定文件字节计，不含构建缓存、临时副本和其他权重格式。

- 对照本地文件与固定提交的上游元数据。大文件对照 LFS SHA-256，常规文件对照 Git blob 标识。运行工具对每个实际文件另核长度与 SHA-256。下载验证并不检查仓库里清单外的可执行文件，务必使用自有干净目录。
- 已在 Apple Silicon 原生环境检查 Silero、Smart Turn 和 BGE 的最小推理路径，并独立验证两种托管来源的小文件获取与重复执行。零输入、合成音和短文本只说明接口可用。
- 三个组合整理自 Apple Silicon 本地运行方式。已在干净上游源码副本检查适配包导入和入口，按固定文件校验本机权重，并对已运行的 AmphionLive 网关做只读身份检查。没有在另一台空机器上重新编译、加载全部模型或验证 Linux CUDA 环境。
- 已知权重文件与源码版本并不能固定所有运行时依赖。记录设备、驱动、包清单、量化、测试输入类型和结果；不同硬件或版本的验收不能互相替代。
