# dandelion

ROS 2、OpenCV、NVIDIA Jetson / CUDAを中心に、ロボティクスとコンピュータビジョンのソフトウェアを作り、記事や登壇で共有しています。

登壇資料、技術記事、書籍などは個人ページにまとめています: **https://atinfinity.github.io/**

<p align="left">
  <a href="https://x.com/dandelion1124"><img height="20" src="https://img.shields.io/badge/@dandelion1124-follow-000000?logo=x&style=flat" alt="X @dandelion1124" /></a>
  <a href="https://github.com/atinfinity"><img height="20" src="https://img.shields.io/github/followers/atinfinity?label=follow&logo=github&style=flat" alt="GitHub followers" /></a>
  <a href="https://qiita.com/dandelion1124"><img height="20" src="https://qiita-badge.apiapi.app/s/dandelion1124/posts.svg" alt="Qiita posts" /></a>
  <a href="https://qiita.com/dandelion1124"><img height="20" src="https://qiita-badge.apiapi.app/s/dandelion1124/contributions.svg" alt="Qiita contributions" /></a>
  <a href="https://www.docswell.com/user/dandelion1124"><img height="20" src="https://atinfinity.github.io/img/badges/docswell.svg" alt="Docswell" /></a>
  <a href="https://www.slideshare.net/YasuhiroYoshimura"><img height="20" src="https://atinfinity.github.io/img/badges/slideshare.svg" alt="SlideShare" /></a>
</p>

## 使っている技術

<p>
  <img height="20" src="https://atinfinity.github.io/img/badges/cpp.svg" alt="C++" />
  <img height="20" src="https://atinfinity.github.io/img/badges/python.svg" alt="Python" />
  <img height="20" src="https://atinfinity.github.io/img/badges/ros2.svg" alt="ROS 2" />
  <img height="20" src="https://atinfinity.github.io/img/badges/opencv.svg" alt="OpenCV" />
  <img height="20" src="https://atinfinity.github.io/img/badges/cuda.svg" alt="CUDA" />
  <img height="20" src="https://atinfinity.github.io/img/badges/jetson.svg" alt="NVIDIA Jetson" />
  <img height="20" src="https://atinfinity.github.io/img/badges/isaacsim.svg" alt="Isaac Sim" />
  <img height="20" src="https://atinfinity.github.io/img/badges/gazebo.svg" alt="Gazebo" />
  <img height="20" src="https://atinfinity.github.io/img/badges/docker.svg" alt="Docker" />
</p>

## 主な公開ソフトウェア

### ROS 2・ロボティクス

- [glim_localization](https://github.com/atinfinity/glim_localization): GLIMをライブラリとして使う、3D地図上でのLiDAR-IMU自己位置推定
- [fastdds_transport_viz](https://github.com/atinfinity/fastdds_transport_viz): ROS 2の各トピックが使うFast DDSのトランスポートと、その理由を表示
- [hierarchical_map_server](https://github.com/atinfinity/hierarchical_map_server): Nav2で広域を走行するための、多重解像度のタイル地図サーバー
- [pointcloud-map-gui](https://github.com/atinfinity/pointcloud-map-gui): 点群からROS 2の占有格子地図を書き出すGUIツール

### シミュレーション・AIエージェント

- [agentic-sim-world-gen](https://github.com/atinfinity/agentic-sim-world-gen): テキスト、間取り図、写真からIsaac Simのワールドを生成するエージェント
- [kachaka_isaac_sim](https://github.com/atinfinity/kachaka_isaac_sim): 家庭用ロボット「カチャカ」のIsaac Simシミュレータ（非公式）
- [cc-calendar](https://github.com/atinfinity/cc-calendar): Claude Codeのセッションを週間カレンダーで表示するローカルツール

### Docker環境

- [l4t-ros2-docker](https://github.com/atinfinity/l4t-ros2-docker): Jetson向けのROS 2環境
- [nvidia-egl-desktop-ros2](https://github.com/atinfinity/nvidia-egl-desktop-ros2): NVIDIA GPU対応のKDE PlasmaデスクトップでROS 2を使う環境

## GitHubの統計

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="img/stats-dark.svg" />
  <img src="img/stats-light.svg" width="640" alt="GitHubでの活動の統計" />
</picture>
