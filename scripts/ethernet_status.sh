#!/bin/sh

address=$(ip -4 -o addr show dev eth0 scope global 2>/dev/null | awk '{print $4}' | cut -d/ -f1 | head -n1)

if [ -n "$address" ]; then
	echo "%{F#ffffff}  %{F#ffffff}$address%{u-}"
else
	echo "%{F#ffffff}  %{u-} Disconnected"
fi
