# 🛡️ IntrusionGuard: Hybrid AI Network Defense

A real-time Intrusion Detection System (IDS) that monitors network traffic and uses Machine Learning to identify threats.

## 🚀 How it Works
* **Live Sniffing**: Uses Scapy to capture raw packets from the network interface.
* **Hybrid Intelligence**: Combines a **Random Forest** (Supervised) for known patterns and an **Isolation Forest** (Unsupervised) for anomaly detection.
* **Real-Time Visualization**: A Flask-SocketIO dashboard that plots traffic on a live map and log table.

## 🛠️ Technical Stack
- **AI**: Scikit-Learn, Pandas, NumPy
- **Backend**: Flask, Socket.io
- **Frontend**: HTML5, Bootstrap, Leaflet.js
- **Network**: Scapy

## 🧠 Model Access
Due to GitHub's file size limits, the pre-trained `expert_rf_model.joblib` (145MB) must be downloaded separately and placed in the `/models` directory.