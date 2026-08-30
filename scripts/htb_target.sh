#!/bin/sh

target_file="$HOME/.config/polybar/shapes/scripts/target"
read -r ip_target name_target < "$target_file" 2>/dev/null || true

	if [ -n "$ip_target" ] && [ -n "$name_target" ]; then
		echo "%{F#ffffff}什%{F#ffffff} $ip_target - $name_target "
	elif [ -n "$ip_target" ]; then
		echo "%{F#ffffff}什%{F#ffffff} $ip_target "
	else
		echo "%{F#ffffff}什%{u-}%{F#ffffff} No target "
	fi
