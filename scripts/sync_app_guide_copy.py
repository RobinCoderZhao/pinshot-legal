#!/usr/bin/env python3
"""Export approved, localized instructions without making the website depend on an app checkout."""
import argparse
import json
from pathlib import Path
import re
import subprocess

ROOT = Path(__file__).resolve().parents[1]
LOCALES = ["en", "zh-Hans", "zh-Hant", "ja", "es", "fr"]
KEYS = [
    "start_intro", "unified_select", "unified_preview", "workspace_start_save_title",
    "workspace_start_review_detail", "workspace_start_save_detail",
    "help_place_title", "help_place_info", "help_pair_title", "help_pair_info",
    "gps_keep_copy", "gps_library_only", "gps_library_note", "gps_no_embed",
    "gps_track_range", "gps_track_gap", "gps_time_help",
    "gps_verify", "gps_verify_note", "gps_verify_help", "gps_undo_history",
    "gps_undo_batch", "workspace_more", "gps_undo_note",
    "unified_mode_auto", "unified_auto_explanation", "unified_mode_tracks", "unified_tracks_explanation",
    "unified_mode_photos", "unified_photos_explanation", "unified_estimate_notice",
    "workspace_replace_title", "workspace_replace_description_ios", "workspace_replace_description_mac",
    "help_workspace_files_title", "help_workspace_files_description_ios", "help_workspace_files_description_mac",
    "help_batch_scope_title", "help_batch_scope_description",
    "help_workspace_scan_title", "help_workspace_scan_description",
    "help_workspace_pending_title", "help_workspace_pending_description",
    "next_file_receipts", "next_file_receipts_info",
    "help_journeys_title", "help_journeys_description", "journey_share_map", "journey_preview_note",
    "next_trip_clear", "next_trip_clear_note",
    "help_scanner_capture_time_title", "help_scanner_capture_time_description",
    "help_scanner_edited_media_title", "help_scanner_edited_media_description",
    "help_format_support_title", "help_format_support_description",
    "help_scanner_screenshot_skip_title", "help_scanner_screenshot_skip_description",
    "workspace_inspect", "media_inspector_entry_description", "gpx_intro",
]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--app-root", required=True, type=Path)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    languages = {}
    for locale in LOCALES:
        path = args.app_root / "GPSImage" / f"{locale}.lproj" / "Localizable.strings"
        entries = dict(re.findall(r'^"([^"\\]+)"\s*=\s*("(?:[^"\\]|\\.)*");', path.read_text(), re.M))
        languages[locale] = {key: json.loads(entries[key]) for key in KEYS}
    output = ROOT / "scripts" / "app_guide_copy.json"
    if args.check:
        current = json.loads(output.read_text())
        if current["languages"] != languages:
            raise SystemExit("Website instructions differ from the app. Review, then sync again.")
    else:
        commit = subprocess.check_output(["git", "-C", str(args.app_root), "rev-parse", "HEAD"], text=True).strip()
        output.write_text(json.dumps({"sourceCommit": commit, "languages": languages}, ensure_ascii=False, indent=2) + "\n")
    print("Six-language app instruction snapshot is consistent.")


if __name__ == "__main__":
    main()
