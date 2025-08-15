@echo off
chcp 65001 >nul
title Video Trajectory Tool - 動画弾道描画ツール

echo ==========================================
echo    Video Trajectory Tool - 動画弾道描画ツール
echo ==========================================
echo.
echo 動画を取り込んで弾道線を描画するツールを起動します
echo.
echo 機能:
echo - 動画ファイル読み込み (MP4, AVI, MOV など)
echo - 動画上でクリックして弾道の開始点・終了点を設定
echo - 弾道線を自動計算してリアルタイム表示
echo - 弾道付きの静止画・動画を保存
echo.
echo 使用方法:
echo 1. 動画を選択ボタンで動画ファイルを読み込み
echo 2. 動画上をクリックしてスタート点を設定
echo 3. 再度クリックしてターゲット点を設定
echo 4. 弾道線が自動で描画されます
echo 5. 保存ボタンで結果を保存
echo.

python video_trajectory_tool.py

if errorlevel 1 (
    echo.
    echo ツールの実行でエラーが発生しました。
    echo Pythonやライブラリが正しくインストールされているか確認してください。
    echo.
    echo 必要なライブラリ:
    echo - tkinter (標準搭載)
    echo - opencv-python
    echo - numpy  
    echo - PIL (Pillow)
    echo - matplotlib
    echo.
    echo インストール方法:
    echo pip install opencv-python numpy Pillow matplotlib
    echo.
    pause
) else (
    echo.
    echo ツールが正常に終了しました。
)

pause