# Changelog

## [0.1.0] - 2026-07-02

初回リリース。

- Live Sync: 指定ライトの向きを Workbench ビューポート影方向
  （`scene.display.light_direction`）に追従させるトグル
  （ON 時に即1回同期。depsgraph 更新とフレーム変更の両方に反応）
- 任意のライトタイプを対象（Sun / Spot / Area / Point）
- N パネルに Viewport Shadow Settings（Light Direction / Shadow Shift /
  Shadow Focus / Shadow / Shadow Intensity）のミラー表示
- N パネルのタブ名を Preferences から変更可能（デフォルト `ShadowSync`）
- `light_direction` の内部座標規約（Y/Z 入れ替え + X/Z 反転）への変換を実装
