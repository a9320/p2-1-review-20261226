# CHUNKS_MANIFEST · givegpt.rar · base64 分块（9 块）

**目标文件**：`givegpt.rar`，49178 字节，SHA-256 `f0fe4c63d859f4d37d916c25ab6781d0cd34b94c2507b8dd869abad34939d4ae`。
**拼法**：按 part01 → part09 顺序，把每个 `chunks/partNN.txt` 的全部文本原样（无换行、无空白）依次拼接，
得到 65572 个字符的 base64 串；`base64.b64decode(...)` 后应为 49178 字节且 sha256 一致。
每块长度是 4 的倍数，可单独解码。

| 块 | 字符数 | 文本 sha256 | 解码字节数 | 解码后 sha256 |
|---|---|---|---|---|
| `part01.txt` | 8000 | `b75a430cbfa236b0f9e48b5bc5ca7dbd659e119df028d8d7cdccaa87680413ba` | 6000 | `48326462542ae76a3492f1949432f2961c384afbdfe7077096b9ebec9d97ddea` |
| `part02.txt` | 8000 | `8266eb19436afea2abe992b432606eea11f083ca8d22e84b23d4a1a9ef2ec53b` | 6000 | `0b594d173bf3c998f3e769b3cb2984645f92ec3b5b2f2d6f1c6ecdde2d20818d` |
| `part03.txt` | 8000 | `671bd5f444e0c6832d0b7d57a23b7e379599893d92fc35767aee51d0abe9e1c2` | 6000 | `7e9e3ac9688c098e1532b25bea428829a18f0804143e396a198b31ffbfdbf761` |
| `part04.txt` | 8000 | `4ddbd3a0132b1f0d9b9815649fcf7f3f7c2d94f31391d7a4e8d69b54a16f73ec` | 6000 | `41e598bdff3a972e7b74e6bcd9027f7a2cb5cb693d24ad6042240505ed748be2` |
| `part05.txt` | 8000 | `5bfc4344bcc06e2835fdf5d6e94ab45fdaf9afbba1b08d1b6c95e1f7a342edfc` | 6000 | `dd3fa4170f69fcd714c2a3807ad6393ffbfd72d517de392ea8e6da3862e0442f` |
| `part06.txt` | 8000 | `471f10fa6277d8bc5f89a81b43e896f7d6aa698a21d74d9a88dde6a04f0672bf` | 6000 | `0acf6ae93d83e99b66bdfff956a25b5b496c41f7b58338ab67881d5f3b5d0edf` |
| `part07.txt` | 8000 | `1cec0993cbeeecc23e534d2a7d970407e05129d4590c6a9a65aa56bf6d5363e8` | 6000 | `948063e21b00ab4a495ab3dd2fc5555224cb190448c1c6254032e29b98e6780c` |
| `part08.txt` | 8000 | `238a167fa80f28725264103f54ddd6b04618b3d44cba3dac3480bb3816d6ee93` | 6000 | `ced3569ae9db9be708d7cf01886361779dc1da2b9cd74d2bc7233b9ab62af584` |
| `part09.txt` | 1572 | `d023a60eeefaab636ac36b6eece12058edc84df731b83be50f770473d2744935` | 1178 | `82aaec98cbf5e19d2af671fce48a7dac90cf4828e372b85d82e4652deeb0d7f8` |

## 机器可读清单（JSON；顺序即拼接顺序）

```json
[{"part": "part01.txt", "chars": 8000, "text_sha256": "b75a430cbfa236b0f9e48b5bc5ca7dbd659e119df028d8d7cdccaa87680413ba", "decoded_bytes": 6000, "decoded_sha256": "48326462542ae76a3492f1949432f2961c384afbdfe7077096b9ebec9d97ddea"}, {"part": "part02.txt", "chars": 8000, "text_sha256": "8266eb19436afea2abe992b432606eea11f083ca8d22e84b23d4a1a9ef2ec53b", "decoded_bytes": 6000, "decoded_sha256": "0b594d173bf3c998f3e769b3cb2984645f92ec3b5b2f2d6f1c6ecdde2d20818d"}, {"part": "part03.txt", "chars": 8000, "text_sha256": "671bd5f444e0c6832d0b7d57a23b7e379599893d92fc35767aee51d0abe9e1c2", "decoded_bytes": 6000, "decoded_sha256": "7e9e3ac9688c098e1532b25bea428829a18f0804143e396a198b31ffbfdbf761"}, {"part": "part04.txt", "chars": 8000, "text_sha256": "4ddbd3a0132b1f0d9b9815649fcf7f3f7c2d94f31391d7a4e8d69b54a16f73ec", "decoded_bytes": 6000, "decoded_sha256": "41e598bdff3a972e7b74e6bcd9027f7a2cb5cb693d24ad6042240505ed748be2"}, {"part": "part05.txt", "chars": 8000, "text_sha256": "5bfc4344bcc06e2835fdf5d6e94ab45fdaf9afbba1b08d1b6c95e1f7a342edfc", "decoded_bytes": 6000, "decoded_sha256": "dd3fa4170f69fcd714c2a3807ad6393ffbfd72d517de392ea8e6da3862e0442f"}, {"part": "part06.txt", "chars": 8000, "text_sha256": "471f10fa6277d8bc5f89a81b43e896f7d6aa698a21d74d9a88dde6a04f0672bf", "decoded_bytes": 6000, "decoded_sha256": "0acf6ae93d83e99b66bdfff956a25b5b496c41f7b58338ab67881d5f3b5d0edf"}, {"part": "part07.txt", "chars": 8000, "text_sha256": "1cec0993cbeeecc23e534d2a7d970407e05129d4590c6a9a65aa56bf6d5363e8", "decoded_bytes": 6000, "decoded_sha256": "948063e21b00ab4a495ab3dd2fc5555224cb190448c1c6254032e29b98e6780c"}, {"part": "part08.txt", "chars": 8000, "text_sha256": "238a167fa80f28725264103f54ddd6b04618b3d44cba3dac3480bb3816d6ee93", "decoded_bytes": 6000, "decoded_sha256": "ced3569ae9db9be708d7cf01886361779dc1da2b9cd74d2bc7233b9ab62af584"}, {"part": "part09.txt", "chars": 1572, "text_sha256": "d023a60eeefaab636ac36b6eece12058edc84df731b83be50f770473d2744935", "decoded_bytes": 1178, "decoded_sha256": "82aaec98cbf5e19d2af671fce48a7dac90cf4828e372b85d82e4652deeb0d7f8"}]
```

