set -eu

# Fail before replacing the checkout if the installed generator predates packaged profiles.
python -c 'from platform_sdk_generator.config import Config, foundry_config_path; Config.load_config(foundry_config_path())'

# List of specific file paths to exclude
EXCLUDED_PATHS=(
    "Makefile"
    "scripts/generate_sdk.sh"
    "scripts/generate_spec.sh"
    "scripts/parse_version.py"
    ".policy.yml"
    ".excavator.yml"
    "changelog"
    ".git"
    "tmp"
    "venv"
    ".github"
)

TMP_DIR=$(mktemp -d)

for EXCLUDED_PATH in "${EXCLUDED_PATHS[@]}"; do
    TARGET_PATH="$TMP_DIR/$EXCLUDED_PATH"
    mkdir -p $(dirname $TARGET_PATH)
    cp -r $EXCLUDED_PATH $TARGET_PATH > /dev/null 2>&1 || true
done

# Remove everything in the current directory
shopt -s dotglob  # make sure to remove files that start with "."
rm -rf ./*

# Move files back from the temporary directory
rsync -av "$TMP_DIR/" ./ &> /dev/null

# Clean up the temporary directory
rm -rf "$TMP_DIR"

python -m platform_sdk_generator \
    --profile foundry \
    --output_dir . \
    --manifest_path "tmp/manifest.yml" \
    --version v1 --ir_path "tmp/combined-ir.json" \
    --version v2 --ir_path "tmp/combined-ir.json" \
    --version v3 --ir_path "tmp/federated-ir.json" \
    --npm-snippets
