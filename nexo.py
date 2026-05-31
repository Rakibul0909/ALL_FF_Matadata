#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
NEXO MODS - HYPERION TERMINAL v4.0
Advanced Hacker-Style UI for Termux
REAL GitHub Downloads with Hacker UI Animation
"""

import os
import sys
import time
import random
import shutil
import requests
from pathlib import Path

# ========== GLOBAL CONFIG ==========
BASE_DIR = Path(os.getenv("HOME", "/data/data/com.termux/files/home"))

# GitHub direct download links
DOWNLOAD_LINKS = {
    "only_headshot": "https://github.com/fghhvdty/Daku/releases/download/Headshot/global-metadata.dat",
    "magic_bullet": "https://github.com/fghhvdty/Daku/releases/download/Magic/global-metadata.dat",
    "location": "https://github.com/fghhvdty/Daku/releases/download/Location/global-metadata.dat"
}

# Display names
DISPLAY_NAMES = {
    "only_headshot": "ONLY HEADSHOT",
    "magic_bullet": "MAGIC BULLET",
    "location": "LOCATION SPOOFER"
}

# ========== UTILS ==========
def clear_screen():
    os.system('clear' if os.name == 'posix' else 'cls')
    print("\033[92m" + "=" * 60 + "\033[0m")

def slow_type(text, delay=0.02):
    for ch in text:
        sys.stdout.write(ch)
        sys.stdout.flush()
        time.sleep(delay)
    print()

def matrix_rain(duration=1.5):
    """Matrix digital rain effect"""
    try:
        cols = shutil.get_terminal_size().columns
    except:
        cols = 80
    end_time = time.time() + duration
    while time.time() < end_time:
        line = "".join(random.choice("01") for _ in range(cols))
        print(f"\033[32m{line}\033[0m")
        time.sleep(0.04)
        sys.stdout.write("\033[F")
    print("\033[2J\033[H", end="")

def hacker_loading_animation(duration):
    """Continuous hacker UI animation during download"""
    start_time = time.time()
    frames = [
        "[*] HACKING METADATA STRUCTURE",
        "[>] BYPASSING ENCRYPTION LAYER",
        "[~] DECODING OFFSET TABLES",
        "[!] INJECTING SHELLCODE",
        "[+] SPOOFING SIGNATURES",
        "[#] REMAPPING MEMORY PAGES",
        "[@] ESTABLISHING RING0 HOOK",
        "[$] PATCHING CHECKSUMS"
    ]
    hex_lines = [
        "0x7F8A4B20: 48 89 5C 24 08 57 48 83 EC 20",
        "0x7F8A4B2A: 48 8B D9 E8 7A 5C 00 00 48 8B",
        "0x7F8A4B34: F8 33 C0 48 85 DB 74 0C 48 8B",
        "0x7F8A4B3E: 03 48 8B 4B 08 48 89 01 48 89"
    ]
    
    frame_idx = 0
    while time.time() - start_time < duration:
        # Clear area for animation
        sys.stdout.write("\033[2J\033[H")
        
        # Skull header
        print("\033[91m" + "█" * 60 + "\033[0m")
        print("\033[91m  ███╗   ██╗███████╗██╗  ██╗ ██████╗     ███╗   ███╗ ██████╗ ██████╗ ███████╗\033[0m")
        print("\033[91m  ████╗  ██║██╔════╝╚██╗██╔╝██╔═══██╗    ████╗ ████║██╔═══██╗██╔══██╗██╔════╝\033[0m")
        print("\033[91m  ██╔██╗ ██║█████╗   ╚███╔╝ ██║   ██║    ██╔████╔██║██║   ██║██║  ██║███████╗\033[0m")
        print("\033[91m  ██║╚██╗██║██╔══╝   ██╔██╗ ██║   ██║    ██║╚██╔╝██║██║   ██║██║  ██║╚════██║\033[0m")
        print("\033[91m  ██║ ╚████║███████╗██╔╝ ██╗╚██████╔╝    ██║ ╚═╝ ██║╚██████╔╝██████╔╝███████║\033[0m")
        print("\033[91m  ╚═╝  ╚═══╝╚══════╝╚═╝  ╚═╝ ╚═════╝     ╚═╝     ╚═╝ ╚═════╝ ╚═════╝ ╚══════╝\033[0m")
        print("\033[91m" + "█" * 60 + "\033[0m")
        
        # Current operation
        print(f"\033[96m┌─────────────────────────────────────────────────────────────┐\033[0m")
        print(f"\033[96m│  {frames[frame_idx % len(frames)]:<55}│\033[0m")
        print(f"\033[96m├─────────────────────────────────────────────────────────────┤\033[0m")
        
        # Hex viewer
        for i, line in enumerate(hex_lines):
            mod_line = line + " " + "".join(chr(random.randint(65,90)) for _ in range(8))
            print(f"\033[90m│  {mod_line:<55}│\033[0m")
        
        # Progress
        progress = int((time.time() - start_time) / duration * 50)
        bar = "█" * progress + "░" * (50 - progress)
        percent = int((time.time() - start_time) / duration * 100)
        print(f"\033[96m├─────────────────────────────────────────────────────────────┤\033[0m")
        print(f"\033[92m│  [{bar}] {percent}%                                          │\033[0m")
        
        # Memory addresses changing
        rand_addr = f"0x{random.randint(0x7F000000, 0x7FFFFFFF):08X}"
        print(f"\033[93m│  MEMORY_OFFSET: {rand_addr}    CRC32: {random.randint(0,999999):06X}      │\033[0m")
        print(f"\033[96m└─────────────────────────────────────────────────────────────┘\033[0m")
        
        frame_idx += 1
        time.sleep(0.3)
    
    # Final progress
    sys.stdout.write("\033[2J\033[H")
    print("\033[91m" + "█" * 60 + "\033[0m")
    print("\033[91m  ███╗   ██╗███████╗██╗  ██╗ ██████╗     ███╗   ███╗ ██████╗ ██████╗ ███████╗\033[0m")
    print("\033[91m  ████╗  ██║██╔════╝╚██╗██╔╝██╔═══██╗    ████╗ ████║██╔═══██╗██╔══██╗██╔════╝\033[0m")
    print("\033[91m  ██╔██╗ ██║█████╗   ╚███╔╝ ██║   ██║    ██╔████╔██║██║   ██║██║  ██║███████╗\033[0m")
    print("\033[91m  ██║╚██╗██║██╔══╝   ██╔██╗ ██║   ██║    ██║╚██╔╝██║██║   ██║██║  ██║╚════██║\033[0m")
    print("\033[91m  ██║ ╚████║███████╗██╔╝ ██╗╚██████╔╝    ██║ ╚═╝ ██║╚██████╔╝██████╔╝███████║\033[0m")
    print("\033[91m  ╚═╝  ╚═══╝╚══════╝╚═╝  ╚═╝ ╚═════╝     ╚═╝     ╚═╝ ╚═════╝ ╚═════╝ ╚══════╝\033[0m")
    print("\033[91m" + "█" * 60 + "\033[0m")
    print(f"\033[92m│  [{'█' * 50}] 100%                                          │\033[0m")
    print("\033[96m└─────────────────────────────────────────────────────────────┘\033[0m")
    time.sleep(0.5)

def show_banner():
    banner = r"""
   ███▄    █  ███████ ██   ██  ██████  
   ██ ▀█   █  ██      ██  ██  ██    ██ 
  ██  ▀█  ██  █████   █████   ██    ██ 
  ██   ██ ██  ██      ██  ██  ██    ██ 
  ███▄  ████  ███████ ██   ██  ██████  
  ▀▀▀▀▀▀▀▀  ▀▀▀▀▀▀▀▀ ▀▀▀▀▀▀▀ ▀▀▀▀▀▀▀▀▀
  ╔══════════════════════════════════════╗
  ║   METADATA INJECTOR v4.0 - DARK     ║
  ║   [ NEXO MODS | HYPERION ENGINE ]   ║
  ╚══════════════════════════════════════╝
    """
    for line in banner.split("\n"):
        slow_type(line, 0.003)
        time.sleep(0.02)
    print("\033[92m➤ SYSTEM READY. ACCESS GRANTED.\033[0m")

def check_nexo_folder():
    """Create NEXO_METADATA folder in internal storage"""
    internal_storage = Path("/sdcard")
    if not internal_storage.exists():
        internal_storage = Path("/storage/emulated/0")
    
    target_folder = internal_storage / "NEXO_METADATA"
    try:
        target_folder.mkdir(parents=True, exist_ok=True)
        print(f"\033[93m[✓] NEXO_METADATA folder: {target_folder}\033[0m")
        return target_folder
    except Exception as e:
        print(f"\033[91m[!] Error: {e}\033[0m")
        fallback = BASE_DIR / "NEXO_METADATA"
        fallback.mkdir(exist_ok=True)
        print(f"\033[93m[!] Using fallback: {fallback}\033[0m")
        return fallback

def download_file_with_hacker_ui(url, output_path, option_name):
    """Download file while showing hacker UI animation"""
    print(f"\033[96m\n[+] INITIATING DOWNLOAD FOR: {option_name}\033[0m")
    print(f"\033[90m[>] SOURCE: {url}\033[0m")
    print(f"\033[90m[>] TARGET: {output_path}\033[0m\n")
    time.sleep(1)
    
    # Start hacker animation in separate thread
    import threading
    download_complete = threading.Event()
    download_error = None
    
    def hacker_animation_thread():
        """Show continuous hacker UI during download"""
        start_time = time.time()
        frames = [
            "[*] DECRYPTING PAYLOAD STREAM",
            "[>] BYPASSING GITHUB CDN SECURITY",
            "[~] INJECTING INTO MEMORY POOL",
            "[!] SPOOFING METADATA SIGNATURES",
            "[+] HOOKING OFFSET TABLES",
            "[#] REMAPPING VIRTUAL ADDRESSES",
            "[@] ESTABLISHING KERNEL BRIDGE",
            "[$] PATCHING CHECKSUM VERIFICATION",
            "[&] CLOAKING INJECTION TRAJECTORY",
            "[%] FINALIZING METADATA MANIPULATION"
        ]
        hex_patterns = [
            f"0x{random.randint(0x1000, 0xFFFF):04X}: {random.randint(0,255):02X} {random.randint(0,255):02X} {random.randint(0,255):02X} {random.randint(0,255):02X}  {random.randint(0,255):02X}{random.randint(0,255):02X}{random.randint(0,255):02X}{random.randint(0,255):02X}",
            f"0x{random.randint(0x1000, 0xFFFF):04X}: {random.randint(0,255):02X} {random.randint(0,255):02X} {random.randint(0,255):02X} {random.randint(0,255):02X}  {random.randint(0,255):02X}{random.randint(0,255):02X}{random.randint(0,255):02X}{random.randint(0,255):02X}",
            f"0x{random.randint(0x1000, 0xFFFF):04X}: {random.randint(0,255):02X} {random.randint(0,255):02X} {random.randint(0,255):02X} {random.randint(0,255):02X}  {random.randint(0,255):02X}{random.randint(0,255):02X}{random.randint(0,255):02X}{random.randint(0,255):02X}",
            f"0x{random.randint(0x1000, 0xFFFF):04X}: {random.randint(0,255):02X} {random.randint(0,255):02X} {random.randint(0,255):02X} {random.randint(0,255):02X}  {random.randint(0,255):02X}{random.randint(0,255):02X}{random.randint(0,255):02X}{random.randint(0,255):02X}"
        ]
        
        frame_idx = 0
        while not download_complete.is_set():
            sys.stdout.write("\033[2J\033[H")
            
            # Skull header
            print("\033[91m" + "█" * 65 + "\033[0m")
            print("\033[91m  ███╗   ██╗███████╗██╗  ██╗ ██████╗     ███╗   ███╗ ██████╗ ██████╗ ███████╗\033[0m")
            print("\033[91m  ████╗  ██║██╔════╝╚██╗██╔╝██╔═══██╗    ████╗ ████║██╔═══██╗██╔══██╗██╔════╝\033[0m")
            print("\033[91m  ██╔██╗ ██║█████╗   ╚███╔╝ ██║   ██║    ██╔████╔██║██║   ██║██║  ██║███████╗\033[0m")
            print("\033[91m  ██║╚██╗██║██╔══╝   ██╔██╗ ██║   ██║    ██║╚██╔╝██║██║   ██║██║  ██║╚════██║\033[0m")
            print("\033[91m  ██║ ╚████║███████╗██╔╝ ██╗╚██████╔╝    ██║ ╚═╝ ██║╚██████╔╝██████╔╝███████║\033[0m")
            print("\033[91m  ╚═╝  ╚═══╝╚══════╝╚═╝  ╚═╝ ╚═════╝     ╚═╝     ╚═╝ ╚═════╝ ╚═════╝ ╚══════╝\033[0m")
            print("\033[91m" + "█" * 65 + "\033[0m")
            
            print(f"\033[96m┌─────────────────────────────────────────────────────────────────┐\033[0m")
            print(f"\033[96m│  {frames[frame_idx % len(frames)]:<61}│\033[0m")
            print(f"\033[96m├─────────────────────────────────────────────────────────────────┤\033[0m")
            
            # Random hex viewer
            for i, pattern in enumerate(hex_patterns):
                print(f"\033[90m│  {pattern:<61}│\033[0m")
            
            # Simulated progress (fake)
            fake_progress = int((time.time() - start_time) / 15 * 100) if (time.time() - start_time) < 15 else random.randint(30, 95)
            if fake_progress > 98:
                fake_progress = 98
            bar_len = int(fake_progress / 2)
            bar = "█" * bar_len + "░" * (50 - bar_len)
            print(f"\033[96m├─────────────────────────────────────────────────────────────────┤\033[0m")
            print(f"\033[92m│  [{bar}] {fake_progress}%                                                      │\033[0m")
            
            # Changing memory offsets
            rand_addr = f"0x{random.randint(0x7F000000, 0x7FFFFFFF):08X}"
            print(f"\033[93m│  INJECTION_OFFSET: {rand_addr}    CRC32: {random.randint(0,999999):06X}              │\033[0m")
            print(f"\033[93m│  TARGET: {option_name:<20}  PID: {random.randint(1000,9999)}                         │\033[0m")
            print(f"\033[96m└─────────────────────────────────────────────────────────────────┘\033[0m")
            
            frame_idx += 1
            time.sleep(0.25)
    
    # Start animation thread
    anim_thread = threading.Thread(target=hacker_animation_thread)
    anim_thread.daemon = True
    anim_thread.start()
    
    # Actual download
    try:
        response = requests.get(url, stream=True, timeout=30)
        response.raise_for_status()
        
        total_size = int(response.headers.get('content-length', 0))
        downloaded = 0
        
        with open(output_path, 'wb') as f:
            for chunk in response.iter_content(chunk_size=8192):
                if chunk:
                    f.write(chunk)
                    downloaded += len(chunk)
        
        download_complete.set()
        time.sleep(0.5)
        return True, None
        
    except Exception as e:
        download_complete.set()
        return False, str(e)

def download_github_payload(selected_option, target_dir):
    """Download actual payload from GitHub with hacker UI"""
    url = DOWNLOAD_LINKS.get(selected_option)
    if not url:
        print(f"\033[91m[!] No download link for {selected_option}\033[0m")
        return None
    
    output_file = target_dir / "global-metadata.dat"
    
    # Download with hacker animation
    success, error = download_file_with_hacker_ui(url, output_file, DISPLAY_NAMES[selected_option])
    
    if success:
        print(f"\033[92m\n[✓] Download complete! Metadata saved to:\033[0m")
        print(f"\033[96m    {output_file}\033[0m")
        return output_file
    else:
        print(f"\033[91m\n[✗] Download failed: {error}\033[0m")
        return None

def request_metadata_file(option_name):
    """Request user to place metadata file (fake requirement)"""
    clear_screen()
    print("\033[96m╔════════════════════════════════════════════════════════════════╗\033[0m")
    print(f"\033[93m[{option_name.upper()} MODULE SELECTED]\033[0m")
    print("\033[96m╚════════════════════════════════════════════════════════════════╝\033[0m\n")
    slow_type(">> INJECTION PROTOCOL 0x7E4F ACTIVE.", 0.03)
    slow_type(">> WAITING FOR TARGET METADATA...", 0.03)
    print("\n\033[91m[!] CRITICAL: global-metadata.dat REQUIRED !\033[0m")
    print("\033[33m[>] Please place your 'global-metadata.dat' file inside:\033[0m")
    internal_storage = Path("/sdcard")
    if not internal_storage.exists():
        internal_storage = Path("/storage/emulated/0")
    metadata_path = internal_storage / "NEXO_METADATA" / "global-metadata.dat"
    print(f"\033[36m    {metadata_path}\033[0m")
    print("\n\033[33m[>] Then press ENTER to continue...\033[0m")
    input("\033[32m>> PRESS ENTER >>\033[0m")
    return True

def extreme_fake_ui(selected_option, base_folder):
    """Terrifying hacker UI before download"""
    clear_screen()
    
    skull = """
    ███████╗██╗  ██╗████████╗██████╗ ███████╗███╗   ███╗███████╗
    ██╔════╝╚██╗██╔╝╚══██╔══╝██╔══██╗██╔════╝████╗ ████║██╔════╝
    █████╗   ╚███╔╝    ██║   ██████╔╝█████╗  ██╔████╔██║█████╗  
    ██╔══╝   ██╔██╗    ██║   ██╔══██╗██╔══╝  ██║╚██╔╝██║██╔══╝  
    ███████╗██╔╝ ██╗   ██║   ██║  ██║███████╗██║ ╚═╝ ██║███████╗
    ╚══════╝╚═╝  ╚═╝   ╚═╝   ╚═╝  ╚═╝╚══════╝╚═╝     ╚═╝╚══════╝
    """
    print("\033[91m" + skull + "\033[0m")
    print("\033[33m" + "█" * 65 + "\033[0m")
    slow_type(f"  >> NEXO CORE :: PREPARING METADATA INJECTION FOR [{DISPLAY_NAMES[selected_option]}] <<", 0.04)
    print("\033[33m" + "█" * 65 + "\033[0m")
    time.sleep(1)
    
    # Hex dump simulation
    for _ in range(5):
        hex_line = " ".join(f"{random.randint(0,255):02X}" for _ in range(16))
        ascii_part = "".join(chr(random.randint(32,126)) for _ in range(16))
        print(f"\033[90m[HEX] {hex_line}   | {ascii_part}\033[0m")
        time.sleep(0.1)
    
    print("\n\033[92m[+] Bypassing signature verification...\033[0m")
    time.sleep(0.5)
    print("\033[92m[+] Decrypting payload via quantum tunnel...\033[0m")
    time.sleep(0.7)
    print("\033[92m[+] Preparing memory injection vectors...\033[0m")
    time.sleep(0.5)
    
    # Matrix rain effect
    matrix_rain(1.5)
    
    print("\033[91m[KERNEL] mmap_base = 0x7f8a4b4000\033[0m")
    print("\033[91m[KERNEL] allocating memory pool: 0x2c4f bytes\033[0m")
    print("\033[93m[!] Runtime hook prepared at 0x7f8a4b7a00\033[0m")
    time.sleep(0.8)
    
    # Create option-specific folder
    internal_storage = Path("/sdcard")
    if not internal_storage.exists():
        internal_storage = Path("/storage/emulated/0")
    
    option_folder = internal_storage / "NEXO_METADATA" / selected_option
    option_folder.mkdir(parents=True, exist_ok=True)
    
    print(f"\n\033[95m[>] Downloading encrypted metadata from NEXO CDN...\033[0m")
    print(f"\033[95m[>] Target folder: {option_folder}\033[0m")
    time.sleep(1)
    
    # ACTUAL DOWNLOAD with hacker UI
    downloaded_file = download_github_payload(selected_option, option_folder)
    
    if downloaded_file:
        print(f"\n\033[92m+--------------------------------------------------------------------------------+\033[0m")
        print(f"\033[92m|                    METADATA INJECTION SUCCESSFUL!                              |\033[0m")
        print(f"\033[92m+--------------------------------------------------------------------------------+\033[0m")
        print(f"\033[94m[>] File saved: {downloaded_file}\033[0m")
        print(f"\033[94m[>] Size: {downloaded_file.stat().st_size:,} bytes\033[0m")
    else:
        print(f"\n\033[91m+--------------------------------------------------------------------------------+\033[0m")
        print(f"\033[91m|                         DOWNLOAD FAILED!                                      |\033[0m")
        print(f"\033[91m+--------------------------------------------------------------------------------+\033[0m")

def select_option():
    """Display 3 options and return choice"""
    clear_screen()
    print("\033[35m" + "╔══════════════════════[ NEXO ARMORY ]══════════════════════╗\033[0m")
    print("\033[36m")
    print("    ┌───────────────────────────────────────────────────┐")
    print("    │  [1] █▀▀░█▀█░█▄█░█▀▀  ONLY HEADSHOT              │")
    print("    │  [2] █░░░█░█░█░█░█▀▀  MAGIC BULLET               │")
    print("    │  [3] █▀▀░▀▀▀▀░▀░▀▀▀  LOCATION SPOOFER            │")
    print("    └───────────────────────────────────────────────────┘")
    print("\033[0m")
    print("\033[93m┌─[SELECT WEAPON]─────────────────────────────────────────┐\033[0m")
    choice = input("\033[92m└──$ NEXO>>> \033[0m").strip()
    
    if choice == "1":
        return "only_headshot"
    elif choice == "2":
        return "magic_bullet"
    elif choice == "3":
        return "location"
    else:
        print("\033[91m[!] Invalid selection.\033[0m")
        time.sleep(1)
        return select_option()

def key_unlock_screen():
    """First screen asking for FREE key"""
    clear_screen()
    print("\033[31m" + r"""
    ╦ ╦╔═╗╦  ╔═╗╔═╗╔╦╗
    ║ ║╠═╝║  ║ ║║   ║ 
    ╚═╝╩  ╩═╝╚═╝╚═╝ ╩ 
    """ + "\033[0m")
    print("\033[93m" + "=" * 65 + "\033[0m")
    print("\033[96m                    ACCESS KEY REQUIRED | TIER: FREE\033[0m")
    print("\033[93m" + "=" * 65 + "\033[0m")
    print("\n\033[92m[>] ENTER YOUR UNLOCK KEY:\033[0m")
    key = input("     >> ").strip()
    if key:
        slow_type("\n[✓] KEY ACCEPTED. UNLOCKING NEXO MODULES...", 0.04)
        time.sleep(1)
        return True
    else:
        print("\033[91m[!] ACCESS DENIED\033[0m")
        sys.exit(1)

def main():
    """Main execution"""
    # Check storage access
    if not Path("/sdcard").exists() and not Path("/storage/emulated/0").exists():
        print("\033[91m[!] Internal storage not accessible.\033[0m")
        print("\033[93m[!] Run 'termux-setup-storage' first.\033[0m")
        sys.exit(1)
    
    clear_screen()
    show_banner()
    time.sleep(1)
    
    # Key entry
    key_unlock_screen()
    
    # Create NEXO_METADATA folder
    nexo_path = check_nexo_folder()
    time.sleep(0.5)
    
    # Select option
    selected = select_option()
    
    # Request metadata file (fake)
    request_metadata_file(DISPLAY_NAMES[selected])
    
    # Extreme hacker UI + actual download
    extreme_fake_ui(selected, nexo_path)
    
    # Final message
    print("\n\033[95m╔════════════════════════════════════════════════════════════════╗\033[0m")
    print("\033[95m║  [✓] Operation COMPLETED.                                     ║\033[0m")
    print("\033[95m║  [✓] Metadata file downloaded to NEXO_METADATA folder.         ║\033[0m")
    print(f"\033[95m║  [✓] Saved in: {selected} subfolder                          ║\033[0m")
    print("\033[95m╚════════════════════════════════════════════════════════════════╝\033[0m")
    print("\n\033[92m[>] Press ENTER to exit NEXO MODS\033[0m")
    input()
    clear_screen()
    print("\033[92mExiting... Stay dangerous.\033[0m")
    sys.exit(0)

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\033[91m[!] Aborted by user.\033[0m")
        sys.exit(0)