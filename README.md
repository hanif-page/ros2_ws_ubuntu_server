# Ubuntu Server 24.04.4 VM From Mac M1 (through SSH Terminal)

credit: Muhammad Ammar Hanif (13224087) and Gemini Pro

## Part 1: VM Boot & Network Initialization

To begin your development session, the headless compute layer must be brought online.

1. **Boot the Hypervisor:** Open VMware Fusion on your Mac and start the **Ubuntu Server 24.04** virtual machine.
2. **Log In:** Once the terminal prompt appears, log in with your credentials (e.g., username: `hanif-ubuntu`).
3. **Verify Network Assignment:** To ensure the local network bridge is active and assigned correctly, run:
   ```bash
   ip a
   ```
4. **Identify the IP:** Look for the `ens160`. Note the `inet` address (example: `192.168.103.130`)
5. **Background Execution:** You do not need to keep interacting with this VMware window. Leave it running quietly in the background; all further development will be handled natively from the Mac.

## Part 2: IDE Configuration (VS Code Remote SSH)

Instead of using basic terminal editors like Nano, we connect the native macOS Visual Studio Code directly into the Ubuntu VM for a full graphical IDE experience.

### 1. Install the Extension
* Open VS Code on your Mac.
* Navigate to the Extensions tab and install **Remote - SSH** (by Microsoft).

### 2. Configure the SSH Host
* Press `Cmd + Shift + P` to open the Command Palette.
* Type **Remote-SSH: Open SSH Configuration File** and select your default config (usually `~/.ssh/config`).
* Add your VM's network profile:
  ```text
  Host ROS2_Ubuntu_VM
      HostName 192.168.103.130
      User hanif-ubuntu
    ```
* Save and close the file.

### 3. Connect and Mount the Workspace
* Press `Cmd + Shift + P` and select **Remote-SSH: Connect to Host**.
* Choose **ROS2_Ubuntu_VM** and enter the password when prompted.
* Once the green SSH indicator appears in the bottom left, click **Open Folder** in the explorer and enter the path to your ROS 2 workspace: `/home/hanif-ubuntu/ros2_ws`.

## Part 3: System Testing Pipelines

Ensure you have sourced your environment in any terminal before running these tests:
```bash
source /opt/ros/jazzy/setup.bash
source ~/ros2_ws/install/setup.bash
```

#### Simple Test: DDS Middleware Verification
To prove the network layer is routing successfully:
* **Terminal 1 (Publisher)**: `ros2 run demo_nodes_py talker`
* **Terminal 2 (Subscriber)**: `ros2 run demo_nodes_py listener`

#### Intermediate Test: Custom Frequency Pipeline
This tests a custom multi-node workspace simulating a 64-point FFT digital frequency analyzer pipeline.
1. Building the Workspace
```bash
cd ~/ros2_ws
colcon build --packages-select frequency_pipeline
```
2. Run the Sensor Node (Terminal 1):
Generates and publishes the 64-point float array to the /`fft_spectrum` topic.
```bash
ros2 run frequency_pipeline sensor
```
3. Run the Analyzer Node (Terminal 2):
Subscribes to the array, processes the data, and outputs the peak magnitude and bin index.
```bash
ros2 run frequency_pipeline analyzer
```

## Part 4: Telemetry & Data Visualization (Foxglove)

Foxglove Studio natively renders the DDS network topics and custom arrays directly on the Mac M1 GPU.

### 1. Start the WebSocket Bridge (Inside the VM)
Open a terminal inside your VM (via VS Code or SSH) and launch the Foxglove bridge to expose the network:
```bash
source /opt/ros/jazzy/setup.bash

ros2 launch foxglove_bridge foxglove_bridge_launch.xml port:=8765
```

### 2. Connect the Native Client (On Mac)
* Open the native Foxglove Studio application on macOS.
* Click Open Connection -> Foxglove WebSocket.
* Enter the VM's network URL: `ws://192.168.103.130:8765`
* Click Open.

### 3. Visualize the Pipeline
* While your `sensor_node` is running, add a new **Raw Messages** panel in Foxglove.
* Select the `/fft_spectrum` topic to view the live JSON stream of your simulated 64-point data array in real-time.

## Part 5: 3D Physics Simulation (Gazebo Harmonic)

This architecture splits Gazebo: the mathematical physics engine runs headless on the Ubuntu VM, while the 3D graphics are rendered natively by the Mac.

### 1. Start the Headless Physics Server (Inside the VM)
In a VM terminal, execute the underlying simulation without triggering the UI layer:
```bash
export GZ_IP=192.168.103.130

export GZ_PARTITION=sim_network

gz sim -s -r empty.sdf
```

### 2. Bridge Gazebo to ROS2 (Inside the VM)
In a second VM terminal, map the simulation clock (or any sensor) to the ROS 2 DDS network:
```bash
source /opt/ros/jazzy/setup.bash

ros2 run ros_gz_bridge parameter_bridge /clock@rosgraph_msgs/msg/Clock[gz.msgs.Clock
```

### 3. Launch the 3D Render GUI (On Mac)
Open a native **macOS terminal** (do not SSH). Inject the Mac's IP to intercept the simulation network and spawn the native GUI:
```bash
# Replace <MAC_IP> with your Mac's actual Wi-Fi IP address
# Finding the <MAC_IP> can be found at the very bottom of this README.

export GZ_IP=<MAC_IP>

export GZ_PARTITION=sim_network

export GZ_RELAY=192.168.103.130

gz sim -g
```

_The Gazebo window will now launch natively on your host machine, providing hardware-accelerated access to the physics sandbox running inside the VM._

## Utility: Finding Mac Local IP Address

For the native macOS Gazebo GUI to successfully intercept the physics network running inside the Ubuntu VM, you must bind the `GZ_IP` environment variable to your Mac's exact local network address.

Open a native macOS terminal window and run the following command. This queries the active Wi-Fi interface (`en0`) and prints just the IP address:

```bash
ipconfig getifaddr en0
```
_(Note: If you are hardwired via an Ethernet cable or USB-C dock and this command returns a blank line, your active interface might be different. Try `ipconfig getifaddr en1` or `ipconfig getifaddr en7`)_
