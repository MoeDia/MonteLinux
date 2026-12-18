# SSD: hand the drive its unused blocks at every start, in the background, so it stays fast.
fstrim -a >/dev/null 2>&1 &
