# visqol · ViSQOL 参考音频质量评测

先按[共用流程](../../common/README.md)设置 `ID=visqol`，空库权重约 0.017 GiB。核对来源与许可后执行 fetch、verify。

[google/visqol](https://github.com/google/visqol/tree/38d0b0163e441047d4429bf07ad09e5b9031d02c)

### 参考语音质量评估

需要成对的参考与退化音频。公开锁只列模型文件；源码编译还要取得相同提交的构建文件。安装匹配 .bazelversion 的 Bazel 或 Bazelisk，确认编译器与依赖下载可用。先核对[上游构建说明](https://github.com/google/visqol/tree/38d0b0163e441047d4429bf07ad09e5b9031d02c)。

```bash
SRC="$WORK/src/visqol"
checkout_model_source google/visqol 38d0b0163e441047d4429bf07ad09e5b9031d02c "$SRC"
cd "$SRC"
python3.12 -B - "$STORE/visqol/model" <<'PYCODE'
from pathlib import Path
import sys, filecmp
root = Path(sys.argv[1])
files = [p for p in root.rglob("*") if p.is_file()]
assert len(files) == 10
for p in files:
    assert filecmp.cmp(p, Path("model") / p.relative_to(root), shallow=False)
PYCODE
bazel build :visqol -c opt
./bazel-bin/visqol --reference_file "${REF:?参考语音}" --degraded_file "${DEG:?退化语音}" --use_speech_mode --verbose
```

语音模式用内容相同、16 kHz 单声道的授权 WAV。先以相同文件跑通并检查有限 MOS-LQO 值，再换退化版比较。若结果异常，核对输入时长、静音、声道、模式与模型加载日志。缺参考音时标明未测，不改用无参考分数填充。

## 机器清单

```json
{
  "purpose": "ViSQOL 参考音频质量评测",
  "platform": "macos-arm64-or-linux",
  "ports": [],
  "id": "visqol",
  "sources": [
    {
      "repository": "google/visqol",
      "revision": "38d0b0163e441047d4429bf07ad09e5b9031d02c",
      "provider": "github",
      "folder": "visqol/model",
      "files": [
        {"path":"lattice_tcditugenmeetpackhref_ls2_nl60_lr12_bs2048_learn.005_ep2400_train1_7/saved_model.pb","remote":"model/lattice_tcditugenmeetpackhref_ls2_nl60_lr12_bs2048_learn.005_ep2400_train1_7/saved_model.pb","bytes":6579345,"sha256":"321d391eebe759bfa2cf51e5cd00dbf3db12c9487279374e07c188d822639292"},
        {"path":"lattice_tcditugenmeetpackhref_ls2_nl60_lr12_bs2048_learn.005_ep2400_train1_7/variables/variables.data-00000-of-00001","remote":"model/lattice_tcditugenmeetpackhref_ls2_nl60_lr12_bs2048_learn.005_ep2400_train1_7/variables/variables.data-00000-of-00001","bytes":1042352,"sha256":"db9925ade247b0ea27f2fb793a024fd2e146aacd96ec474d8d0cba1212dd69e3"},
        {"path":"lattice_tcditugenmeetpackhref_ls2_nl60_lr12_bs2048_learn.005_ep2400_train1_7/variables/variables.index","remote":"model/lattice_tcditugenmeetpackhref_ls2_nl60_lr12_bs2048_learn.005_ep2400_train1_7/variables/variables.index","bytes":3136,"sha256":"cbdeeca13b3f7a61eb0ce0448b0c774fc4bb9cc8fc4594a772b6ccb0d1b8846d"},
        {"path":"lattice_tcditugenmeetpackhref_ls2_nl60_lr12_bs2048_learn.005_ep2400_train1_7_raw.tflite","remote":"model/lattice_tcditugenmeetpackhref_ls2_nl60_lr12_bs2048_learn.005_ep2400_train1_7_raw.tflite","bytes":2233840,"sha256":"4bd031d6c95594ae2cd1d471aa6611bff26b3bbf816528431ff1741bcd798dc6"},
        {"path":"lattice_tcditugenmeetpackhref_ls2_nl60_lr12_bs2048_learn.005_ep2400_train1_7_raw/saved_model.pb","remote":"model/lattice_tcditugenmeetpackhref_ls2_nl60_lr12_bs2048_learn.005_ep2400_train1_7_raw/saved_model.pb","bytes":6586383,"sha256":"8538b82e97ed95386bd5c66a3d741b1a6eb2b02e01bf17f107420792a20fc0c8"},
        {"path":"lattice_tcditugenmeetpackhref_ls2_nl60_lr12_bs2048_learn.005_ep2400_train1_7_raw/variables/variables.data-00000-of-00001","remote":"model/lattice_tcditugenmeetpackhref_ls2_nl60_lr12_bs2048_learn.005_ep2400_train1_7_raw/variables/variables.data-00000-of-00001","bytes":1042352,"sha256":"db9925ade247b0ea27f2fb793a024fd2e146aacd96ec474d8d0cba1212dd69e3"},
        {"path":"lattice_tcditugenmeetpackhref_ls2_nl60_lr12_bs2048_learn.005_ep2400_train1_7_raw/variables/variables.index","remote":"model/lattice_tcditugenmeetpackhref_ls2_nl60_lr12_bs2048_learn.005_ep2400_train1_7_raw/variables/variables.index","bytes":3136,"sha256":"cbdeeca13b3f7a61eb0ce0448b0c774fc4bb9cc8fc4594a772b6ccb0d1b8846d"},
        {"path":"libsvm_nu_svr_model.txt","remote":"model/libsvm_nu_svr_model.txt","bytes":138117,"sha256":"1e8246ed33bf36dc5c859351f7110f2cd31f98661989715c0fcf974ec48d3e2e"},
        {"path":"tcdaudio14_aacvopus_coresv_svrnsim_n.68_g.01_c1.model","remote":"model/tcdaudio14_aacvopus_coresv_svrnsim_n.68_g.01_c1.model","bytes":138117,"sha256":"1e8246ed33bf36dc5c859351f7110f2cd31f98661989715c0fcf974ec48d3e2e"},
        {"path":"tcdaudio_aacvopus_coresv_grid_nu0.3_c126.237786175_g0.204475514639.model","remote":"model/tcdaudio_aacvopus_coresv_grid_nu0.3_c126.237786175_g0.204475514639.model","bytes":85342,"sha256":"d00544a5c9d1792f2b4ffa7d64bb45df986f007c89b91f83eeeca770f5d328ce"}
      ]
    }
  ]
}
```
