from sentinel_config import MODE
from sentinel_database import initialize_db
from sentinel_real_monitor import start_monitor


if __name__ == "__main__":
    print("\n🛡 Sentinel AI-V3 Multi-Agent SOC Starting...\n")

    initialize_db()

    if MODE == "REAL":
        print("🟢 REAL Monitoring Mode Activated\n")
        start_monitor(MODE)
    else:
        print("🧪 SIMULATOR Mode Activated\n")
        from sentinel_simulator import start_monitor
        start_monitor(MODE)