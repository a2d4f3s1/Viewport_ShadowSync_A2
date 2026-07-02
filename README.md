# ViewportShadowSyncA2

<img src="docs/headline_001.png" alt="Viewport shadows following the sun light" width="720">

シーン内の指定したライトオブジェクトの向きを、ソリッド表示（Workbench）の
ビューポート影方向（**Viewport Shading › Shadow** の Light Direction）に同期させる
Blender アドオン。

- 想定 Blender バージョン: **4.2 LTS** 以降
- 配布形態: **Blender 4.2 Extensions**（`blender_manifest.toml`）
- ライセンス: GPL-3.0-or-later

## 機能

- **Live Sync** — トグル ON の間、対象ライトの向きがビューポート影方向に追従する
  （移動・回転・アニメーション再生のいずれにも反応）。ON にした瞬間に1回同期されるため、
  すぐ OFF に戻せばワンショット同期としても使える。
- **任意のライトに対応** — Sun / Spot / Area / Point を区別しない
  （Point は向きが意味を持たないだけで動作はする）。
- **Viewport Shadow Settings のミラー表示** — Viewport Shading ポップオーバーの
  歯車（Shadow 設定）にある Light Direction / Shadow Shift / Shadow Focus と、
  現在のビューポートの Shadow ON/OFF / Shadow Intensity をパネル内から直接操作できる。
  **これらは表示の再掲であり、アドオンが値を書き換えるのは Light Direction のみ**。
- **Live Sync 状態は .blend に保存** — ファイルを開き直しても ON のまま追従が続く。

## インストール

1. 配布用 ZIP をダウンロード。
2. Blender の **Edit › Preferences › Get Extensions**(または **Add-ons**）から
   **Install from Disk…** を選び、ZIP を指定。
3. **ViewportShadowSyncA2** を有効化。

パネルは 3D ビューポートの N パネル内、**ShadowSync** タブに表示されます
（タブ名はアドオン設定で変更可能）。

## 使い方

<img src="docs/BL_UI_001.png" alt="Shadow Sync panel" width="240">

1. 3D ビューポートで N パネルを開き（`N`）、**ShadowSync** タブに切り替える。
2. **Target Light** に同期元のライトオブジェクトを指定する。
3. **Live Sync** を ON にする。ビューポート影の方向がライトの向きに追従する。
4. 影が表示されない場合は、パネル下部の **Shadow** チェック
   （= Viewport Shading の Shadow）を ON にする。

## 設定（Preferences）

| 項目 | デフォルト | 説明 |
|------|-----------|------|
| Category (N-Panel) | `ShadowSync` | N パネルのタブ名（`bl_category`）。 |

## 補足: 座標系について

`scene.display.light_direction` はワールド空間ベクトルそのままではなく、
Blender 内部（Workbench エンジン）で Y/Z 入れ替え + X/Z 反転されて解釈される
独自規約で格納されています。本アドオンはライトのワールド照射方向をこの規約に
変換してから書き込むため、ライトの向きと影方向が一致します。

## ライセンス

GNU General Public License v3.0 or later。詳細は [LICENSE](viewport_shadow_sync_a2/LICENSE) を参照。
