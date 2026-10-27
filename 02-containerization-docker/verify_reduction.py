# =============================================================================
# verify_reduction.py
# PURPOSE: Automatically compares Docker image footprint between the naive
#          single-stage build and the multi-stage optimized build to verify
#          the 70%+ footprint reduction requirement.
# =============================================================================

import sys
import json
import subprocess


def get_image_size_bytes(image_name: str) -> int:
    """
    Retrieves the exact virtual size of a Docker image in bytes using docker inspect.
    """
    try:
        result = subprocess.run(
            ["docker", "image", "inspect", image_name, "--format", "{{.Size}}"],
            capture_output=True,
            text=True,
            check=True
        )
        return int(result.stdout.strip())
    except (subprocess.CalledProcessError, ValueError) as e:
        print(f"❌ Error inspecting image '{image_name}': {e}")
        print(f"💡 Ensure you have built the image first:\n   docker build -f <Dockerfile> -t {image_name} .")
        sys.exit(1)


def format_size_mb(size_bytes: int) -> str:
    return f"{size_bytes / (1024 * 1024):.1f} MB"


def main():
    naive_image = "ml-app:naive"
    optimized_image = "ml-app:multistage"

    print("\n" + "=" * 70)
    print(" 🐳 DOCKER ML ENVIRONMENT FOOTPRINT REDUCTION REPORT")
    print("=" * 70)

    print(f"\n🔍 Inspecting Docker images...")
    naive_bytes = get_image_size_bytes(naive_image)
    optimized_bytes = get_image_size_bytes(optimized_image)

    saved_bytes = naive_bytes - optimized_bytes
    reduction_pct = (saved_bytes / naive_bytes) * 100

    print(f"\n📦 Baseline Naive Image    ({naive_image:20}): {format_size_mb(naive_bytes):>10}")
    print(f"🚀 Multi-Stage Optimized  ({optimized_image:20}): {format_size_mb(optimized_bytes):>10}")
    print("-" * 70)
    print(f"💾 Storage Saved                              : {format_size_mb(saved_bytes):>10}")
    print(f"📉 Total Footprint Reduction                   : {reduction_pct:>9.2f} %")
    print("-" * 70)

    TARGET_THRESHOLD = 70.0
    if reduction_pct >= TARGET_THRESHOLD:
        print(f"✅ SUCCESS: Footprint reduction exceeds the {TARGET_THRESHOLD}% target threshold! 🎉")
    else:
        print(f"⚠️ WARNING: Reduction was {reduction_pct:.1f}%, which is below target {TARGET_THRESHOLD}%.")

    print("=" * 70 + "\n")


if __name__ == "__main__":
    main()
