# GestureTrack: Real-Time Hand Tracking and Gesture Recognition

[![Project Status: In Development](https://img.shields.io/badge/status-in%20development-yellow.svg)](https://github.com/jaime-rk/GestureTrack)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](https://opensource.org/licenses/MIT)
[![Python Version: 3.9+](https://img.shields.io/badge/python-3.9+-blue.svg)](https://www.python.org/downloads/)

A desktop application that uses Python, OpenCV, and MediaPipe to perform real-time hand tracking and gesture recognition, enabling virtual drawing and application control through a standard webcam.

<!-- TODO: Add a high-quality GIF of the final application in action here. -->
![demo_gif_placeholder](https://user-images.githubusercontent.com/26284955/209860601-526315c1-799d-43d7-84b9-1f251c5b8827.png)


## About The Project

GestureTrack was born from a desire to explore the capabilities of modern computer vision in a practical, interactive way. The project aims to create a robust framework for interpreting hand movements as digital commands. It is built with modularity and performance in mind, leveraging the high-speed processing of MediaPipe for landmark detection and the versatility of OpenCV for video processing and visualization.

This project serves as a hands-on guide to building a real-world computer vision application, from initial setup to a feature-rich tool.

### Core Technologies

*   **Python 3:** The core language orchestrating the entire application.
*   **OpenCV:** Used for camera interfacing, image processing, and rendering the user display.
*   **MediaPipe:** Google's high-fidelity, cross-platform framework for building multimodal ML pipelines. We use its "Hands" solution for unparalleled real-time hand tracking.

## Key Features

The project is being developed in stages. Here is a breakdown of the current and planned features.

### Planned for Initial Release (MVP)
*   **Real-Time Hand Detection:** High-performance detection of one or more hands in the webcam feed.
*   **Hand Landmark Visualization:** Renders a 21-point skeleton over the detected hand for precise tracking and debugging.
*   **Basic Gesture Recognition:**
    *   Differentiates between an **open palm** and a **closed fist**.
    *   Detects a specific "drawing" gesture (e.g., pointed index finger).
*   **On-Screen Gesture Display:** Displays the currently detected gesture as text overlay on the video feed.
*   **Virtual Drawing Canvas:** Allows the user to draw on a separate virtual canvas by moving their finger in the air.

### Future Expansion
*   **Advanced Gesture Library:** Support for a wider range of static and dynamic gestures (e.g., swipe left/right, pinch-to-zoom).
*   **System Control:** Use gestures to control system functions like volume, media playback, or presentations.
*   **Configuration File:** Allow users to customize settings like brush color, thickness, and gesture sensitivity via an external `config.json` file.
*   **UI/UX Improvements:** A more polished user interface using a graphical toolkit like Tkinter or PyQt.

## Project Roadmap

Follow the project's progress through our planned milestones:

*   [ ] **Milestone 1: Core Setup & Hand Detection:** Configure the development environment and implement real-time hand detection and skeleton visualization from a live webcam feed.
*   [ ] **Milestone 2: Basic Gesture Recognition:** Implement the logic to classify basic gestures (open/closed fist) and display the result on-screen.
*   [ ] **Milestone 3: Virtual Drawing Canvas:** Create the functionality to draw on a digital canvas using a designated finger landmark.
*   [ ] **Milestone 4: Code Refactoring & Modularity:** Refactor the initial script into a professional, object-oriented structure with clear modules (`detector`, `recognizer`, `canvas`).
*   [ ] **Milestone 5: Configuration & Polish:** Implement an external configuration file and refine the overall user experience.

## Getting Started

To get a local copy up and running, follow these steps.

### Prerequisites

*   Python 3.9 or higher
*   `pip` package manager

### Installation

1.  **Clone the repository:**
```sh
    git clone https://github.com/Jaime-Cg-si/Gesture-Track.git
    cd GestureTrack
```
2.  **Create and activate a virtual environment:**
```sh
    # Create the virtual environment
    python3 -m venv venv

    # Activate it (on macOS/Linux)
    source venv/bin/activate

    #(For Windows, use `venv\Scripts\activate`)
```

3. **Install dependencies:**
(This step will be updated once we have a requirements.txt file)

### Usage

Once the dependencies are installed, you can run the main application:

```sh
    python main.py
```

This will launch a window displaying your webcam feed with the hand tracking and gesture recognition overlays

### License

Distributed under the MIT License. See LICENSE for more information.

