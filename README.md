# life-story-models

The models that the app 我的家 runs on the phone. The files are in [Releases](../../releases); the app reads `manifest.json` to know where they are, how large they are and what their SHA-256 is. Nothing of any family and no code of the app is in here.

手机 App「我的家」在手机上用的模型。文件在 [Releases](../../releases) 里，`manifest.json` 写着每个文件的地址、大小和 SHA-256。

| Pack | Files | Model and author | Licence |
| --- | --- | --- | --- |
| hear | `hear-chuan.*` | Paraformer-large-Chuan, from [WSChuan-ASR](https://huggingface.co/ASLP-lab/WSChuan-ASR) by ASLP-lab; int8 for sherpa-onnx by [csukuangfj](https://huggingface.co/csukuangfj/sherpa-onnx-paraformer-zh-int8-2025-10-07) | Apache 2.0 |
| hear | `hear-all.*` | SenseVoiceSmall by FunAudioLLM, Alibaba Group ([original](https://huggingface.co/FunAudioLLM/SenseVoiceSmall)), trained further on Cantonese as [WSYue-ASR](https://huggingface.co/ASLP-lab/WSYue-ASR) by ASLP-lab; int8 for sherpa-onnx by [csukuangfj](https://huggingface.co/csukuangfj/sherpa-onnx-sense-voice-zh-en-ja-ko-yue-int8-2025-09-09) | WSYue-ASR: Apache 2.0. SenseVoiceSmall: [FunASR Model License 1.1](licenses/FunASR-MODEL_LICENSE.txt) |
| write | `words.gguf` | [Qwen3.5-4B](https://huggingface.co/Qwen/Qwen3.5-4B) by the Qwen team, Alibaba Group; Q4_K_M GGUF by [Unsloth](https://huggingface.co/unsloth/Qwen3.5-4B-GGUF) | Apache 2.0 |
| speak | `speak.*` | [Fun-CosyVoice3-0.5B-2512](https://huggingface.co/FunAudioLLM/Fun-CosyVoice3-0.5B-2512) by FunAudioLLM, Alibaba Group, with its CAM++ speaker encoder and speech tokenizer; converted to GGUF here with the scripts of [qvac-fabric-llm.cpp](https://github.com/tetherto/qvac-fabric-llm.cpp). `speak.voice.gguf` is noise that the engine wants to find, nobody's voice | Apache 2.0 |

The files were converted or quantized as said above, and not changed otherwise. A file larger than GitHub allows is cut into parts (`.part1`, `.part2`): put one after the other they are the file, and its SHA-256 is in the manifest.

Every model keeps its own licence: [Apache 2.0](licenses/Apache-2.0.txt), [FunASR Model License 1.1](licenses/FunASR-MODEL_LICENSE.txt).
