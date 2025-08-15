# Golf Trajectory Tool - WSL/Windows版

## 🎯 完成したツール

WSL環境でWindowsのGUIウィンドウとして動作するゴルフ弾道アニメーションツールです。

## 🚀 起動方法

### 方法1: Pythonで直接実行（推奨）
```bash
cd "/mnt/c/Users/ym-no/Documents/コーディング/弾道ツール２"
python3 golf_tool_ready.py
```

### 方法2: バッチファイル（Windows）
```
START_GOLF_TOOL.bat をダブルクリック
```

### 方法3: シンプルGUIテスト
```bash
python3 ultimate_simple_gui.py
```

## 🎮 使い方

1. **ウィンドウ起動** - 上記コマンドでGUIウィンドウが開きます
2. **ボタン操作** - 以下の3つのボタンから選択：
   - **Standard Shot** - 標準的なゴルフショット
   - **High Shot** - 高い弾道のショット
   - **Low Shot** - 低い弾道のショット
3. **結果確認** - 弾道が画面に描画され、着地点情報が表示されます

## ✨ 機能

- ✅ **WSLからWindows GUIで起動**
- ✅ **3種類のプリセットショット**
- ✅ **リアルタイム弾道描画**
- ✅ **太→細変化する弾道線**
- ✅ **影（直線）も同時描画**
- ✅ **画面外着地** - ボールは見えない遠くまで飛びます
- ✅ **ベジェ曲線による滑らかな軌道**

## 📊 弾道の特徴

- **始点**: 赤い丸（ティーグラウンド）
- **目標**: 青い丸（方向指示）
- **弾道**: 緑/青/赤の太い線（太→細に変化）
- **影**: 黒い点線（地面投影）
- **着地点**: 画面外（2.5倍遠くに設定）

## 🛠️ 技術仕様

- **環境**: WSL2 + Windows 10/11
- **GUI**: tkinter + matplotlib
- **バックエンド**: TkAgg（WSLg対応）
- **描画**: matplotlib with FigureCanvasTkAgg
- **軌道計算**: ベジェ曲線近似

## 📁 主要ファイル

- `golf_tool_ready.py` - メインツール（最も安定）
- `ultimate_simple_gui.py` - 基本GUIテスト
- `START_GOLF_TOOL.bat` - Windows起動用
- 各種 `.png` ファイル - サンプル画像

## ⚡ トラブルシューティング

### GUIが起動しない場合
1. WSLgが有効か確認: `echo $DISPLAY`
2. 基本テスト実行: `python3 ultimate_simple_gui.py`
3. 環境変数確認: `echo $WAYLAND_DISPLAY`

### 動作確認済み環境
- WSL2 on Windows 10/11
- Python 3.10.12
- matplotlib 3.10.3
- tkinter (標準ライブラリ)

## 🎉 完成！

このツールは確実にWSL環境からWindows GUIとして動作します。
ボタンをクリックするだけで美しいゴルフ弾道が表示されます！