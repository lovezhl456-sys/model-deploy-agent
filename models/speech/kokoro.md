# kokoro · Kokoro 82M 离线语音合成

先按[共用流程](../../common/README.md)设置 `ID=kokoro`，空库权重约 0.357 GiB。核对来源与许可后执行 fetch、verify。

[mlx-community/Kokoro-82M-bf16](https://huggingface.co/mlx-community/Kokoro-82M-bf16/tree/a71e4d38b236d968966a2002c4c895dbd12b1c3c)

### 生成一段本地中文语音

先执行 [MLX 环境](../../common/mlx.md)。目录沿用上游的 bf16 名称，不用名字推定所有张量精度。保留 voices 子目录和词典。仅验证单句合成时无需启动 Fish 或 Amphion。

```bash
"$PY" -B - "$STORE/Kokoro-82M-bf16" "$OUT/zh.wav" <<'PY'
import sys
import numpy as np, soundfile as sf
from mlx_audio.tts.utils import load_model
m = load_model(sys.argv[1], model_type="kokoro")
parts = [np.asarray(r.audio).reshape(-1) for r in m.generate(
    text="现在开始本地测试。", voice="zf_xiaoxiao", lang_code="z")]
x = np.concatenate(parts)
assert m.sample_rate == 24000 and np.isfinite(x).all() and np.max(np.abs(x)) > .001
sf.write(sys.argv[2], x, 24000, subtype="PCM_16")
print("samples", x.size)
PY
```

检查 WAV 为 24 kHz、可播放，复听是否完整。无声查音色路径；英文分词失败查英文词典与模型包。进程退出即释放，保存本次合成片段供当地复核。

## 机器清单

```json
{
  "purpose": "Kokoro 82M 离线语音合成",
  "platform": "macos-arm64",
  "ports": [],
  "id": "kokoro",
  "sources": [
    {
      "repository": "mlx-community/Kokoro-82M-bf16",
      "revision": "a71e4d38b236d968966a2002c4c895dbd12b1c3c",
      "provider": "hf",
      "folder": "Kokoro-82M-bf16",
      "files": [
        {"path":"DONATE.md","remote":"DONATE.md","bytes":2562,"sha256":"cf31b6b09359786af5ec0de74b59b026b1fdaa0f575c8f64f221a74274ce433b"},
        {"path":"README.md","remote":"README.md","bytes":536,"sha256":"31766be53abd2b182fea067461e935eb6399dbe0e1ce8d165afb1f1c64895b30"},
        {"path":"SAMPLES.md","remote":"SAMPLES.md","bytes":5956,"sha256":"96b7cc1978491ae89097367952c563d1f7110ae15473a7f5353a0f84b39cc6d1"},
        {"path":"VOICES.md","remote":"VOICES.md","bytes":7625,"sha256":"ec7e4941ad7e194af61e3455928528a9ff5360c7c505e412efab27d6a69ea106"},
        {"path":"config.json","remote":"config.json","bytes":2351,"sha256":"5abb01e2403b072bf03d04fde160443e209d7a0dad49a423be15196b9b43c17f"},
        {"path":"kokoro-v1_0.safetensors","remote":"kokoro-v1_0.safetensors","bytes":327115152,"sha256":"4e9ecdf03b8b6cf906070390237feda473dc13327cb8d56a43deaa374c02acd8"},
        {"path":"voices/af_alloy.pt","remote":"voices/af_alloy.pt","bytes":523425,"sha256":"6d877149dd8b348fbad12e5845b7e43d975390e9f3b68a811d1d86168bef5aa3"},
        {"path":"voices/af_alloy.safetensors","remote":"voices/af_alloy.safetensors","bytes":522320,"sha256":"5bb848d02ade7e37981809acad52a1761ef7a586ff9f30d02d65fd71c4af95f9"},
        {"path":"voices/af_aoede.pt","remote":"voices/af_aoede.pt","bytes":523425,"sha256":"c03bd1a4c3716c2d8eaa3d50022f62d5c31cfbd6e15933a00b17fefe13841cc4"},
        {"path":"voices/af_aoede.safetensors","remote":"voices/af_aoede.safetensors","bytes":522320,"sha256":"23809148777f2a2378983dd856bc14b9c261018279f916f98c23d86e844409a5"},
        {"path":"voices/af_bella.pt","remote":"voices/af_bella.pt","bytes":523425,"sha256":"8cb64e02fcc8de0327a8e13817e49c76c945ecf0052ceac97d3081480e8e48d6"},
        {"path":"voices/af_bella.safetensors","remote":"voices/af_bella.safetensors","bytes":522320,"sha256":"112d310468cbb3cf23404d3d0b50ad3adf017b87bf38bf9edd15f4ad572df6a3"},
        {"path":"voices/af_heart.pt","remote":"voices/af_heart.pt","bytes":523425,"sha256":"0ab5709b8ffab19bfd849cd11d98f75b60af7733253ad0d67b12382a102cb4ff"},
        {"path":"voices/af_heart.safetensors","remote":"voices/af_heart.safetensors","bytes":522320,"sha256":"2c1c733b0e6576c810e268d3e440c21dea4e0f0131a3ba4cfc98d7fe6136d094"},
        {"path":"voices/af_jessica.pt","remote":"voices/af_jessica.pt","bytes":523435,"sha256":"cdfdccb8cc975aa34ee6b89642963b0064237675de0e41a30ae64cc958dd4e87"},
        {"path":"voices/af_jessica.safetensors","remote":"voices/af_jessica.safetensors","bytes":522320,"sha256":"c358448e4277b79e8b13b92033711660a1a2205c3940c2dfb16698b99fed58a8"},
        {"path":"voices/af_kore.pt","remote":"voices/af_kore.pt","bytes":523420,"sha256":"8bfbc512321c3db49dff984ac675fa5ac7eaed5a96cc31104d3a9080e179d69d"},
        {"path":"voices/af_kore.safetensors","remote":"voices/af_kore.safetensors","bytes":522320,"sha256":"c491174280cb1ad25210a842f2f34b46a9ef904ec6f6a8e784839531795fa278"},
        {"path":"voices/af_nicole.pt","remote":"voices/af_nicole.pt","bytes":523430,"sha256":"c5561808bcf5250fe8c5f5de32caf2d94f27e57e95befdb098c5c85991d4c5da"},
        {"path":"voices/af_nicole.safetensors","remote":"voices/af_nicole.safetensors","bytes":522320,"sha256":"574656386022c81a029e9a72558191925f44c3de2dad2fa2e45751938557d062"},
        {"path":"voices/af_nova.pt","remote":"voices/af_nova.pt","bytes":523420,"sha256":"e0233676ddc21908c37a1f102f6b88a59e4e5c1bd764983616eb9eda629dbcd2"},
        {"path":"voices/af_nova.safetensors","remote":"voices/af_nova.safetensors","bytes":522320,"sha256":"242b9a0a01eac1ac2865c69fc617a756b20d86df82d5fae3970533e2312ca50e"},
        {"path":"voices/af_river.pt","remote":"voices/af_river.pt","bytes":523425,"sha256":"e149459bd9c084416b74756b9bd3418256a8b839088abb07d463730c369dab8f"},
        {"path":"voices/af_river.safetensors","remote":"voices/af_river.safetensors","bytes":522320,"sha256":"82c866b0b976d50e82cbd781ac7bc771471ce5bd21decf05ab92812a08fb1c04"},
        {"path":"voices/af_sarah.pt","remote":"voices/af_sarah.pt","bytes":523425,"sha256":"49bd364ea3be9eb3e9685e8f9a15448c4883112a7c0ff7ab139fa4088b08cef9"},
        {"path":"voices/af_sarah.safetensors","remote":"voices/af_sarah.safetensors","bytes":522320,"sha256":"4940072182542f54c1035d1daf4c1cf3136ca9baa9ac57c8e006b4befcc50be6"},
        {"path":"voices/af_sky.pt","remote":"voices/af_sky.pt","bytes":523351,"sha256":"c799548aed06e0cb0d655a85a01b48e7f10484d71663f9a3045a5b9362e8512c"},
        {"path":"voices/af_sky.safetensors","remote":"voices/af_sky.safetensors","bytes":522320,"sha256":"957af332330db8e9bd7f9dc449475a946cb0d7d689afef64b91007bbbf20eaa0"},
        {"path":"voices/am_adam.pt","remote":"voices/am_adam.pt","bytes":523420,"sha256":"ced7e284aba12472891be1da3ab34db84cc05cc02b5889535796dbf2d8b0cb34"},
        {"path":"voices/am_adam.safetensors","remote":"voices/am_adam.safetensors","bytes":522320,"sha256":"a4f60a3b9c20353c2604a17485ba53260502a758681a84d41e8af53cc559d929"},
        {"path":"voices/am_echo.pt","remote":"voices/am_echo.pt","bytes":523420,"sha256":"8bcfdc852bc985fb45c396c561e571ffb9183930071f962f1b50df5c97b161e8"},
        {"path":"voices/am_echo.safetensors","remote":"voices/am_echo.safetensors","bytes":522320,"sha256":"031fc608a900332c4e1a29bd0884f5d0e84bd0348261fa79981e5cbd138c950d"},
        {"path":"voices/am_eric.pt","remote":"voices/am_eric.pt","bytes":523420,"sha256":"ada66f0eefff34ec921b1d7474d7ac8bec00cd863c170f1c534916e9b8212aae"},
        {"path":"voices/am_eric.safetensors","remote":"voices/am_eric.safetensors","bytes":522320,"sha256":"1fb4a61dcee1f114f90886ecf29bc2feed05e29eed9caa6ddb109f1934d73274"},
        {"path":"voices/am_fenrir.pt","remote":"voices/am_fenrir.pt","bytes":523430,"sha256":"98e507eca1db08230ae3b6232d59c10aec9630022d19accac4f5d12fcec3c37a"},
        {"path":"voices/am_fenrir.safetensors","remote":"voices/am_fenrir.safetensors","bytes":522320,"sha256":"9abed964b906c4cae6f404d9849e76260689aea862bc6ca85fc3f5207ba96538"},
        {"path":"voices/am_liam.pt","remote":"voices/am_liam.pt","bytes":523420,"sha256":"c82550757ddb31308b97f30040dda8c2d609a9e2de6135848d0a948368138518"},
        {"path":"voices/am_liam.safetensors","remote":"voices/am_liam.safetensors","bytes":522320,"sha256":"66b65a96e16c3d91035a6e9019d9986ed524d27ce35b487270cdf61c99e3ebad"},
        {"path":"voices/am_michael.pt","remote":"voices/am_michael.pt","bytes":523435,"sha256":"9a443b79a4b22489a5b0ab7c651a0bcd1a30bef675c28333f06971abbd47bd37"},
        {"path":"voices/am_michael.safetensors","remote":"voices/am_michael.safetensors","bytes":522320,"sha256":"3940147ded35deba0bb52e8132f89b719298e0520258c34584358aa5a24da2ea"},
        {"path":"voices/am_onyx.pt","remote":"voices/am_onyx.pt","bytes":523420,"sha256":"e8452be16cd0f6da7b4579eaf7b1e4506e92524882053d86d72b96b9a7fed584"},
        {"path":"voices/am_onyx.safetensors","remote":"voices/am_onyx.safetensors","bytes":522320,"sha256":"b5d6132a5747648d98c82c9c4aaa9cf52d7230e63e403c1cb9c12858446ca5f5"},
        {"path":"voices/am_puck.pt","remote":"voices/am_puck.pt","bytes":523420,"sha256":"dd1d8973f4ce4b7d8ae407c77a435f485dabc052081b80ea75c4f30b84f36223"},
        {"path":"voices/am_puck.safetensors","remote":"voices/am_puck.safetensors","bytes":522320,"sha256":"9a8c2e56413bd2063f814cb4c3885fc425876157369117c3f8258d03c8a9ad89"},
        {"path":"voices/am_santa.pt","remote":"voices/am_santa.pt","bytes":523425,"sha256":"7f2f7582fa2b1f160e90aafe6d0b442a685e773608b6667e545d743b073e97a7"},
        {"path":"voices/am_santa.safetensors","remote":"voices/am_santa.safetensors","bytes":522320,"sha256":"d1f433b57ffccf105ea9e434ea19af6c2a8a7916ba6d1a73c34f0046bd226084"},
        {"path":"voices/bf_alice.pt","remote":"voices/bf_alice.pt","bytes":523425,"sha256":"d292651b6af6c0d81705c2580dcb4463fccc0ff7b8d618a471dbb4e45655b3f3"},
        {"path":"voices/bf_alice.safetensors","remote":"voices/bf_alice.safetensors","bytes":522320,"sha256":"9c77e390d93d9db7c4a7526c3b1f393290a2be46f233b89a00b8188e850c20a8"},
        {"path":"voices/bf_emma.pt","remote":"voices/bf_emma.pt","bytes":523420,"sha256":"d0a423deabf4a52b4f49318c51742c54e21bb89bbbe9a12141e7758ddb5da701"},
        {"path":"voices/bf_emma.safetensors","remote":"voices/bf_emma.safetensors","bytes":522320,"sha256":"8878a75a6661305849eeb1d6293a7177250193616e161b4c3100636434dfe69f"},
        {"path":"voices/bf_isabella.pt","remote":"voices/bf_isabella.pt","bytes":523440,"sha256":"cdd4c37003805104d1d08fb1e05855c8fb2c68de24ca6e71f264a30aaa59eefd"},
        {"path":"voices/bf_isabella.safetensors","remote":"voices/bf_isabella.safetensors","bytes":522320,"sha256":"f7b6076f025649699fcfed1a6debf13049a87afdc7aafc8c72b7d81246db6ead"},
        {"path":"voices/bf_lily.pt","remote":"voices/bf_lily.pt","bytes":523420,"sha256":"6e09c2e481e2d53004d7e5ae7d3a325369e130a6f45c35a6002de75084be9285"},
        {"path":"voices/bf_lily.safetensors","remote":"voices/bf_lily.safetensors","bytes":522320,"sha256":"ee77a419046a765420ac82cb46e8b8cf5754a0b9d20c340fece1d4b18be7ecdb"},
        {"path":"voices/bm_daniel.pt","remote":"voices/bm_daniel.pt","bytes":523430,"sha256":"fc3fce4e9c12ed4dbc8fa9680cfe51ee190a96444ce7c3ad647549a30823fc5d"},
        {"path":"voices/bm_daniel.safetensors","remote":"voices/bm_daniel.safetensors","bytes":522320,"sha256":"b195dec592ee024f57ddc5bf481464596082ba60998a2a295eba90bfc1064f4b"},
        {"path":"voices/bm_fable.pt","remote":"voices/bm_fable.pt","bytes":523425,"sha256":"d44935f3135257a9064df99f007fc1342ff1aa767552b4a4fa4c3b2e6e59079c"},
        {"path":"voices/bm_fable.safetensors","remote":"voices/bm_fable.safetensors","bytes":522320,"sha256":"9fa80184e96d016a744bc13b0b2e7695e55d6b855556fa003325cb1e5ebf2c2b"},
        {"path":"voices/bm_george.pt","remote":"voices/bm_george.pt","bytes":523430,"sha256":"f1bc812213dc59774769e5c80004b13eeb79bd78130b11b2d7f934542dab811b"},
        {"path":"voices/bm_george.safetensors","remote":"voices/bm_george.safetensors","bytes":522320,"sha256":"a3d9b8995cbbe5536f954b6be2a0f1f312f077118ba0d4d2178fc41dc8306672"},
        {"path":"voices/bm_lewis.pt","remote":"voices/bm_lewis.pt","bytes":523425,"sha256":"b5204750dcba01029d2ac9cec17aec3b20a6d64073c579d694a23cb40effbd0e"},
        {"path":"voices/bm_lewis.safetensors","remote":"voices/bm_lewis.safetensors","bytes":522320,"sha256":"e1e68013c21a141efe527aaec561e1174c2f5a6951b3bcecc8396adab315b247"},
        {"path":"voices/ef_dora.pt","remote":"voices/ef_dora.pt","bytes":523420,"sha256":"d9d69b0f8a2b87a345f269d89639f89dfbd1a6c9da0c498ae36dd34afcf35530"},
        {"path":"voices/ef_dora.safetensors","remote":"voices/ef_dora.safetensors","bytes":522320,"sha256":"13f6dfe8a498ce97a384186af045b586db6292869acbfde123a0fa2798229351"},
        {"path":"voices/em_alex.pt","remote":"voices/em_alex.pt","bytes":523420,"sha256":"5eac53f767c3f31a081918ba531969aea850bed18fe56419b804d642c6973431"},
        {"path":"voices/em_alex.safetensors","remote":"voices/em_alex.safetensors","bytes":522320,"sha256":"e3bc4bf56ab47f0d52074cd3f84cd4f1713187285fdd85a545c6e167dfa3ab77"},
        {"path":"voices/em_santa.pt","remote":"voices/em_santa.pt","bytes":523430,"sha256":"aa8620cb96cec705823efca0d956a63e158e09ad41aca934d354b7f0778f63cb"},
        {"path":"voices/em_santa.safetensors","remote":"voices/em_santa.safetensors","bytes":522320,"sha256":"37c44211b77b3f29512f420bd5a2e146c7769a5ad3d904b3455cccd55055db62"},
        {"path":"voices/ff_siwis.pt","remote":"voices/ff_siwis.pt","bytes":523425,"sha256":"8073bf2d2c4b9543a90f2f0fd2144de4ed157e2d4b79ddeb0d5123066171fbc9"},
        {"path":"voices/ff_siwis.safetensors","remote":"voices/ff_siwis.safetensors","bytes":522320,"sha256":"5c659c9b9e12be28b98a4aa0cd6b1e66f359b6381ba5680264e9072945ac32b8"},
        {"path":"voices/hf_alpha.pt","remote":"voices/hf_alpha.pt","bytes":523425,"sha256":"06906fe05746d13a79c5c01e21fd7233b05027221a933c9ada650f5aafc8f044"},
        {"path":"voices/hf_alpha.safetensors","remote":"voices/hf_alpha.safetensors","bytes":522320,"sha256":"e93355a43e6f57e8cfde96874008c858f1fb7fd8b65dd043114d451882cad3f6"},
        {"path":"voices/hf_beta.pt","remote":"voices/hf_beta.pt","bytes":523420,"sha256":"63c0a1a6272e98d43f4511bba40e30dd9c8ceaf5f39af869509b9f51a71c503e"},
        {"path":"voices/hf_beta.safetensors","remote":"voices/hf_beta.safetensors","bytes":522320,"sha256":"976ea52ba7edce5da049c41ef06a663f3807fd470d2ea5c359245dfc2fb00d66"},
        {"path":"voices/hm_omega.pt","remote":"voices/hm_omega.pt","bytes":523425,"sha256":"b55f02a8e8483fffe0afa566e7d22ed8013acf47ad4f6bbee2795a840155703e"},
        {"path":"voices/hm_omega.safetensors","remote":"voices/hm_omega.safetensors","bytes":522320,"sha256":"227f0c710d1169686bf617fac486e8496982e96cc01617a3acd3579db75dd126"},
        {"path":"voices/hm_psi.pt","remote":"voices/hm_psi.pt","bytes":523351,"sha256":"2f0f055cea4f1083f4ef127ece48d71606347f6557dbb961c0ca5740a2da485b"},
        {"path":"voices/hm_psi.safetensors","remote":"voices/hm_psi.safetensors","bytes":522320,"sha256":"03efb26b99e78c8d40ade3217f9c9905f8f84bbad7f21f921e270c036b01144e"},
        {"path":"voices/if_sara.pt","remote":"voices/if_sara.pt","bytes":523425,"sha256":"6c0b253b955fe32f1a1a86006aebe83d050ea95afd0e7be15182f087deedbf55"},
        {"path":"voices/if_sara.safetensors","remote":"voices/if_sara.safetensors","bytes":522320,"sha256":"2f3d092c8ba16f2007e8b234c9a55bdebec614a1e50143e41b39dd7f89fdb45b"},
        {"path":"voices/im_nicola.pt","remote":"voices/im_nicola.pt","bytes":523341,"sha256":"234ed06648649f9bd874b37508ea17560b9c993ef85b4ddb3e3a71e062bd2c12"},
        {"path":"voices/im_nicola.safetensors","remote":"voices/im_nicola.safetensors","bytes":522320,"sha256":"96b62f7d25c3e7efce4f2506beeaa9f63bcc73524c7b2862738c65433fe9ba16"},
        {"path":"voices/jf_alpha.pt","remote":"voices/jf_alpha.pt","bytes":523425,"sha256":"1bf4c9dc69e45ee46183b071f4db766349aac5592acbcfeaf051018048a5d787"},
        {"path":"voices/jf_alpha.safetensors","remote":"voices/jf_alpha.safetensors","bytes":522320,"sha256":"455f78a6ebe633929cf314ce7c4a6b595ad1fb0ec7de6de7bc1d62d37e5264d2"},
        {"path":"voices/jf_gongitsune.pt","remote":"voices/jf_gongitsune.pt","bytes":523351,"sha256":"1b171917f18f351e65f2bf9657700cd6bfec4e65589c297525b9cf3c20105770"},
        {"path":"voices/jf_gongitsune.safetensors","remote":"voices/jf_gongitsune.safetensors","bytes":522320,"sha256":"30d744337db7a7a91185b129dfd24ca86c19f7d46acadf2daf077ba78edaba81"},
        {"path":"voices/jf_nezumi.pt","remote":"voices/jf_nezumi.pt","bytes":523420,"sha256":"d83f007a7f01783b77014561a7d493d327a0210e143440e91c9b697590d27661"},
        {"path":"voices/jf_nezumi.safetensors","remote":"voices/jf_nezumi.safetensors","bytes":522320,"sha256":"65743c88fa1c8d30d7f41e402ce30a6ce461e2b0f8095c252e51905eb0c0754a"},
        {"path":"voices/jf_tebukuro.pt","remote":"voices/jf_tebukuro.pt","bytes":523435,"sha256":"0d6917904438aec85f73a6fa1f7ac2be6481aae47c697834936930a91796c576"},
        {"path":"voices/jf_tebukuro.safetensors","remote":"voices/jf_tebukuro.safetensors","bytes":522320,"sha256":"0cc28d928ce14b2ba4586b4c552edba36828a0961a37649530f80b3ad809bdec"},
        {"path":"voices/jm_kumo.pt","remote":"voices/jm_kumo.pt","bytes":523425,"sha256":"98340afd68b1cee84fe0cd95528cfa6d4b39e416aa75a9df64049d52c8b55896"},
        {"path":"voices/jm_kumo.safetensors","remote":"voices/jm_kumo.safetensors","bytes":522320,"sha256":"9f6b9d85ae099c409193924add0f1c478d7c9b6904ef181f2297154bfe05cc2c"},
        {"path":"voices/pf_dora.pt","remote":"voices/pf_dora.pt","bytes":523425,"sha256":"07e4ff987c5d5a8c3995efd15cc4f0db7c4c15e881b198d8ab7f67ecf51f5eb7"},
        {"path":"voices/pf_dora.safetensors","remote":"voices/pf_dora.safetensors","bytes":522320,"sha256":"9a8d587d60d0e041f593f7e7488943e7a6821f0136961bf0e554572e12c91c77"},
        {"path":"voices/pm_alex.pt","remote":"voices/pm_alex.pt","bytes":523425,"sha256":"cf0ba8c573c2480fc54123683a35cf1e2ae130428e441eb91f9149bdb188a526"},
        {"path":"voices/pm_alex.safetensors","remote":"voices/pm_alex.safetensors","bytes":522320,"sha256":"bec864eaeb05cc1a6fa12777ad31faaae1b2ed6d5eb2a6f7370fb9cdc48e3e2f"},
        {"path":"voices/pm_santa.pt","remote":"voices/pm_santa.pt","bytes":523430,"sha256":"d42103169c5c872abbafb9129133af7e942bb9d272c3cc3b95c203e7d7198c29"},
        {"path":"voices/pm_santa.safetensors","remote":"voices/pm_santa.safetensors","bytes":522320,"sha256":"5009747fd93841c0865830be0f577ed50800b41b2122c469dedf51bb8311f78d"},
        {"path":"voices/zf_xiaobei.pt","remote":"voices/zf_xiaobei.pt","bytes":523435,"sha256":"9b76be63dab4f4f96962030acc0126a9aee9728608fbbe115e2b58a2bd504df6"},
        {"path":"voices/zf_xiaobei.safetensors","remote":"voices/zf_xiaobei.safetensors","bytes":522320,"sha256":"cbda378bbe266c735aa13c94c20b6224f2f8d0e16cf3abe612a4e6d93ebeab51"},
        {"path":"voices/zf_xiaoni.pt","remote":"voices/zf_xiaoni.pt","bytes":523430,"sha256":"95b49f169bf1640f4f43c25e13daa39f7b98d15d00823e83ef5c14b3ced59e49"},
        {"path":"voices/zf_xiaoni.safetensors","remote":"voices/zf_xiaoni.safetensors","bytes":522320,"sha256":"ef37a82850e10eb15f18a4549c76707a8eebd682e61facdda6ee4a4dc4eb0bf0"},
        {"path":"voices/zf_xiaoxiao.pt","remote":"voices/zf_xiaoxiao.pt","bytes":523440,"sha256":"cfaf6f2ded1ee56f1ff94fcd2b0e6cdf32e5b794bdc05b44e7439d44aef5887c"},
        {"path":"voices/zf_xiaoxiao.safetensors","remote":"voices/zf_xiaoxiao.safetensors","bytes":522320,"sha256":"cf507ad2319c50121aca4755cd3b9793bde10eea9aa9caca6cb3b5914d5f258f"},
        {"path":"voices/zf_xiaoyi.pt","remote":"voices/zf_xiaoyi.pt","bytes":523430,"sha256":"b5235dbaeef85a4c613bf78af9a88ff63c25bac5f26ba77e36186d8b7ebf05e2"},
        {"path":"voices/zf_xiaoyi.safetensors","remote":"voices/zf_xiaoyi.safetensors","bytes":522320,"sha256":"1f2b7ce315a84870170ca83b2e4c0a072242bacbbd869f8a3b22377cc7d59e0b"},
        {"path":"voices/zm_yunjian.pt","remote":"voices/zm_yunjian.pt","bytes":523435,"sha256":"76cbf8bad35901d011d9628a2fdceb7b4f1f127e7a3269cb393b3941eb7fc417"},
        {"path":"voices/zm_yunjian.safetensors","remote":"voices/zm_yunjian.safetensors","bytes":522320,"sha256":"a08940c5dd3d8aadfda8a5576aa0f688a184ccbd5e4408d7a2a8144ab1fb3040"},
        {"path":"voices/zm_yunxi.pt","remote":"voices/zm_yunxi.pt","bytes":523425,"sha256":"dbe6e1ce7c3dbaf2f5667432947b638b1c6831ccbe154c4610dbcc44f431e27b"},
        {"path":"voices/zm_yunxi.safetensors","remote":"voices/zm_yunxi.safetensors","bytes":522320,"sha256":"78d8bb5ba4a2ea75a7f22c6148214a7434b436db85dc791a2ddf2aa7f6cc6fab"},
        {"path":"voices/zm_yunxia.pt","remote":"voices/zm_yunxia.pt","bytes":523430,"sha256":"bb2b03b08e84d64e1214440ce3b624987fac177f2eeb5bab8571799a3d980acd"},
        {"path":"voices/zm_yunxia.safetensors","remote":"voices/zm_yunxia.safetensors","bytes":522320,"sha256":"59a4ba431ffa7165b95d5b953097affb71110b3039f81c4439cf0f7464bcb2ee"},
        {"path":"voices/zm_yunyang.pt","remote":"voices/zm_yunyang.pt","bytes":523435,"sha256":"5238ac22e0c7f8b6cdd2eddd6e444b8a700b73c4674d9a047d59a94ff96379a2"},
        {"path":"voices/zm_yunyang.safetensors","remote":"voices/zm_yunyang.safetensors","bytes":522320,"sha256":"8ad45c1077ab0d973ebb85ebb84f797caf6c6b188255c1178511a6feba3a0611"}
      ]
    }
  ]
}
```
