# Ryzen (amd-pstate): prefer performance over energy saving on every core.
for epp in /sys/devices/system/cpu/cpu*/cpufreq/energy_performance_preference; do
    if [ -w "$epp" ]; then echo performance > "$epp"; fi
done
