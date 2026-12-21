set -euo pipefail

URL="https://zenodo.org/records/4002935/files/hirise-map-proj-v3_2.zip?download=1"
MD5="236d9c627db1a5970e77a01a8c8a035a"
EXPECTED_IMAGES=64947
DRIVE_DIR="/content/drive/MyDrive/mars-terrain-classifier"

if [ -n "${COLAB_RELEASE_TAG:-}" ]; then
    DATA_DIR="${MARS_DATA_DIR:-/content/data}"
    if [ -d /content/drive/MyDrive ]; then
        mkdir -p "$DRIVE_DIR"
        ZIP="${ZIP:-$DRIVE_DIR/hirise-map-proj-v3_2.zip}"
    fi
else
    DATA_DIR="${MARS_DATA_DIR:-data}"
fi
ZIP="${ZIP:-$DATA_DIR/hirise-map-proj-v3_2.zip}"
IMG_DIR="$DATA_DIR/hirise-map-proj-v3_2/map-proj-v3_2"

mkdir -p "$DATA_DIR"

if [ "$(find "$IMG_DIR" -name '*.jpg' 2>/dev/null | wc -l)" -eq "$EXPECTED_IMAGES" ]; then
    echo "Data already extracted: $EXPECTED_IMAGES images in $IMG_DIR"
    exit 0
fi

if [ ! -f "$ZIP" ]; then
    echo "Downloading archive (~911 MB) to $ZIP ..."
    curl -L --fail -o "$ZIP.part" "$URL"
    mv "$ZIP.part" "$ZIP"
fi

echo "Verifying md5..."
actual=$(md5sum "$ZIP" | cut -d' ' -f1)
if [ "$actual" != "$MD5" ]; then
    echo "md5 mismatch: $actual (expected $MD5). Delete $ZIP and run the script again." >&2
    exit 1
fi

echo "Extracting to $DATA_DIR/ ..."
unzip -q -o "$ZIP" -d "$DATA_DIR"
