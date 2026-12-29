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

<table>
  <tr>
    <td width="33%" valign="top">
      <a href="https://github.com/atinfinity/glim_localization"><img src="img/works/glim_localization.webp" width="100%" alt="glim_localizationの画面" /></a><br />
      <a href="https://github.com/atinfinity/glim_localization"><b>glim_localization</b></a><br />
      GLIMをライブラリとして使う、3D地図上でのLiDAR-IMU自己位置推定
    </td>
    <td width="33%" valign="top">
      <a href="https://github.com/atinfinity/fastdds_transport_viz"><img src="img/works/fastdds_transport_viz.webp" width="100%" alt="fastdds_transport_vizの画面" /></a><br />
      <a href="https://github.com/atinfinity/fastdds_transport_viz"><b>fastdds_transport_viz</b></a><br />
      ROS 2の各トピックが使うFast DDSのトランスポートと、その理由を表示
    </td>
    <td width="33%" valign="top">
      <a href="https://github.com/atinfinity/hierarchical_map_server"><img src="img/works/hierarchical_map_server.webp" width="100%" alt="hierarchical_map_serverの画面" /></a><br />
      <a href="https://github.com/atinfinity/hierarchical_map_server"><b>hierarchical_map_server</b></a><br />
      Nav2で広域を走行するための、多重解像度のタイル地図サーバー
    </td>
  </tr>
  <tr>
    <td width="33%" valign="top">
      <a href="https://github.com/atinfinity/pointcloud-map-gui"><img src="img/works/pointcloud-map-gui.webp" width="100%" alt="pointcloud-map-guiの画面" /></a><br />
      <a href="https://github.com/atinfinity/pointcloud-map-gui"><b>pointcloud-map-gui</b></a><br />
      点群からROS 2の占有格子地図を書き出すGUIツール
    </td>
    <td width="33%" valign="top">
      <a href="https://github.com/CyberAgentAILab/nav2-keepout-zone-map-creator"><img src="img/works/nav2-keepout-zone-map-creator.webp" width="100%" alt="nav2-keepout-zone-map-creatorの画面" /></a><br />
      <a href="https://github.com/CyberAgentAILab/nav2-keepout-zone-map-creator"><b>nav2-keepout-zone-map-creator</b></a><br />
      占有格子地図と3D点群から、Nav2の侵入禁止領域の地図を作るGUIツール（CyberAgent AI Lab）
    </td>
    <td width="33%" valign="top">
      <a href="https://github.com/atinfinity/agentic-sim-world-gen"><img src="img/works/agentic-sim-world-gen.webp" width="100%" alt="agentic-sim-world-genの画面" /></a><br />
      <a href="https://github.com/atinfinity/agentic-sim-world-gen"><b>agentic-sim-world-gen</b></a><br />
      テキスト、間取り図、写真からIsaac Simのワールドを生成するエージェント
    </td>
  </tr>
  <tr>
    <td width="33%" valign="top">
      <a href="https://github.com/atinfinity/kachaka_isaac_sim"><img src="img/works/kachaka_isaac_sim.webp" width="100%" alt="kachaka_isaac_simの画面" /></a><br />
      <a href="https://github.com/atinfinity/kachaka_isaac_sim"><b>kachaka_isaac_sim</b></a><br />
      家庭用ロボット「カチャカ」のIsaac Simシミュレータ（非公式）
    </td>
    <td width="33%" valign="top">
      <a href="https://github.com/CyberAgentAILab/pointcloud2gazebo"><img src="img/works/pointcloud2gazebo.webp" width="100%" alt="pointcloud2gazeboの画面" /></a><br />
      <a href="https://github.com/CyberAgentAILab/pointcloud2gazebo"><b>pointcloud2gazebo</b></a><br />
      3D点群からGazeboのワールドを生成するツール（CyberAgent AI Lab）
    </td>
    <td width="33%" valign="top">
      <a href="https://github.com/atinfinity/cc-calendar"><img src="img/works/cc-calendar.webp" width="100%" alt="cc-calendarの画面" /></a><br />
      <a href="https://github.com/atinfinity/cc-calendar"><b>cc-calendar</b></a><br />
      Claude Codeのセッションを週間カレンダーで表示するローカルツール
    </td>
  </tr>
  <tr>
    <td width="33%" valign="top">
      <a href="https://github.com/atinfinity/l4t-ros2-docker"><img src="img/works/l4t-ros2-docker.webp" width="100%" alt="l4t-ros2-dockerの画面" /></a><br />
      <a href="https://github.com/atinfinity/l4t-ros2-docker"><b>l4t-ros2-docker</b></a><br />
      Jetson向けのROS 2環境
    </td>
    <td width="33%" valign="top">
      <a href="https://github.com/atinfinity/nvidia-egl-desktop-ros2"><img src="img/works/nvidia-egl-desktop-ros2.webp" width="100%" alt="nvidia-egl-desktop-ros2の画面" /></a><br />
      <a href="https://github.com/atinfinity/nvidia-egl-desktop-ros2"><b>nvidia-egl-desktop-ros2</b></a><br />
      NVIDIA GPU対応のKDE PlasmaデスクトップでROS 2を使う環境
    </td>
  </tr>
</table>

## GitHubの統計

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="img/stats-dark.svg" />
  <img src="img/stats-light.svg" width="640" alt="GitHubでの活動の統計" />
</picture>
