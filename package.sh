#!/bin/sh
# sh package.sh <version>: builds the add-in and makes the zip for the OpenMPC catalog in dist/.
# MPC_VST = a checkout of open-mpc/mpc-vst-plugins.
set -e
cd "$(dirname "$0")"
V=${1:?version}; : "${MPC_VST:?a checkout of open-mpc/mpc-vst-plugins}"
grep -q "^ADDIN_VERSION=$V\$" addin.manifest || { echo "error: addin.manifest has another version than $V" >&2; exit 1; }
sh build.sh arm64
rm -rf dist package; mkdir package
cp addin.manifest LICENSE remove.sh WebMixer.lua WebMixer.ini web/* build/arm64/live-web-mixer.so package/
# the log page compares the files on the MPC with these
sum() { echo "$(sha256sum "$1" | cut -d' ' -f1) $2"; }
{
    echo "Live Web Mixer $V"
    sum WebMixer.lua "/nvme/MPC Documents/Devices/WebMixer/WebMixer.lua"
    for f in WebMixer.lua live-web-mixer.so $(cd web && ls); do sum "package/$f" "/data/mpc-addins/webmixer/$f"; done
} > package/build.txt
python3 "$MPC_VST/tools/release_addin.py" --dir package --version "$V" --repo JoeKays/mpc-live-web-mixer --license MIT -o dist \
    --depends "live-library>=0.1.0" --depends "live-web-server>=0.1.1" \
    --about "All channels and clips of the MPC in a browser, for tablets, phones and computers. No password; closed for the network until you open it." \
    --requires "An MPC with 64-bit software (Gen2); tested on the MPC Live III with MPC OS 3.11. Unverified Controller Scripts on (Preferences, Enhancements)"
python3 "$MPC_VST/tools/catalog_check.py" dist/*.zip --catalog --expect-id webmixer --expect-repo JoeKays/mpc-live-web-mixer
