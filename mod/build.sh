#!/bin/sh
# Compile the mod against your own copy of the game, then collect the fighters.
cd "$(dirname "$0")"; DN=${DOTNET:-$HOME/Library/RhettsMapTools/dotnet/dotnet}; W=${LEGEND_TMP:-$(mktemp -d)}; mkdir -p "$W/src"; cp src/*.cs src/*.csproj "$W/src/"
export DOTNET_CLI_HOME="$W/cli" NUGET_PACKAGES="$W/nuget" DOTNET_CLI_TELEMETRY_OPTOUT=1 DOTNET_NOLOGO=1
"$DN" build "$W/src/LegendOfChris.csproj" -c Release -o "$W/out" > "$W/build.log" 2>&1 || { echo "BUILD FAILED"; grep error "$W/build.log" | sort -u | cut -c1-260 | head -12; exit 1; }
cp "$W/out/LegendOfChris.dll" build/ && python3 pack.py && echo "built $(ls -la build/LegendOfChris.dll | awk '{print $5}') bytes"
