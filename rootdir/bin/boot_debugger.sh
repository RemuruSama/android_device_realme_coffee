#!/vendor/bin/sh
# LineageOS early boot diagnostic logger for ossi

# Ensure oplusreserve2 is mounted
mkdir -p /mnt/vendor/oplusreserve
if ! grep -q "/mnt/vendor/oplusreserve" /proc/mounts; then
    mount -t ext4 /dev/block/by-name/oplusreserve2 /mnt/vendor/oplusreserve
fi

LOG_DIR="/mnt/vendor/oplusreserve/boot_debug"
mkdir -p "$LOG_DIR"
chmod 0777 "$LOG_DIR"

echo "=== Boot debugger started at $(date) ===" >> "$LOG_DIR/debugger.log"

# Continuously stream kernel printk directly from /proc/kmsg
(
    cat /proc/kmsg >> "$LOG_DIR/kmsg.log"
) &

# Continuously stream logcat directly to persistent storage
(
    logcat -b all -v time >> "$LOG_DIR/logcat.log"
) &

# Sync loop to make sure data is committed to disk every second
while true; do
    echo "heartbeat: $(date) uptime: $(uptime)" >> "$LOG_DIR/heartbeat.log"
    sync
    sleep 1
done
