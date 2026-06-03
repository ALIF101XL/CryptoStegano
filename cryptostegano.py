#!/usr/bin/env python3
import subprocess
import sys
import os
import getpass

IMG_EXT = ('.png', '.jpg', '.jpeg', '.gif')

def run_cmd(cmd):
    try:
        subprocess.run(cmd, check=True)
        print("[+] Selesai")
    except subprocess.CalledProcessError as e:
        print(f"[!] Gagal: {e}")
    except FileNotFoundError:
        print(f"[!] Command tidak ditemukan: {cmd[0]}. Install dulu.")

def openssl_encrypt():
    infile = input("File input yang mau dienkripsi: ").strip()
    if not os.path.exists(infile):
        print("[!] File tidak ada"); return

    default_out = infile + ".enc"
    outfile = input(f"Nama file output [{default_out}]: ").strip() or default_out
    pwd = getpass.getpass("Password AES-256: ")
    cmd = ["openssl", "enc", "-aes-256-cbc", "-salt", "-in", infile, "-out", outfile, "-pass", f"pass:{pwd}"]
    run_cmd(cmd)

def openssl_decrypt():
    infile = input("File.enc yang mau didekripsi: ").strip()
    if not os.path.exists(infile):
        print("[!] File tidak ada"); return

    if infile.lower().endswith(".enc"):
        default_out = infile[:-4]
    else:
        default_out = infile + ".txt"

    outfile = input(f"Nama file output [{default_out}]: ").strip() or default_out
    pwd = getpass.getpass("Password AES-256: ")
    cmd = ["openssl", "enc", "-d", "-aes-256-cbc", "-in", infile, "-out", outfile, "-pass", f"pass:{pwd}"]
    run_cmd(cmd)

def steghide_embed():
    cover = input("Gambar cover png/jpg/jpeg/gif: ").strip()
    if not os.path.exists(cover):
        print("[!] File tidak ada"); return
    if not cover.lower().endswith(IMG_EXT):
        print("[!] Ekstensi cover harus png/jpg/jpeg/gif"); return

    secret = input("File yang mau disembunyikan: ").strip()
    if not os.path.exists(secret):
        print("[!] File tidak ada"); return

    base, ext = os.path.splitext(cover)
    default_out = f"stego_{os.path.basename(base)}{ext}"
    outfile = input(f"Nama gambar output [{default_out}]: ").strip() or default_out

    pwd = getpass.getpass("Password steghide: ")
    cmd = ["steghide", "embed", "-cf", cover, "-ef", secret, "-sf", outfile, "-p", pwd, "-f"]
    run_cmd(cmd)

def steghide_extract():
    stego = input("Gambar stego png/jpg/jpeg/gif: ").strip()
    if not os.path.exists(stego):
        print("[!] File tidak ada"); return
    if not stego.lower().endswith(IMG_EXT):
        print("[!] Ekstensi harus png/jpg/jpeg/gif"); return

    default_out = "pesan.txt"
    outfile = input(f"Nama file hasil ekstrak [{default_out}]: ").strip() or default_out

    pwd = getpass.getpass("Password steghide: ")
    cmd = ["steghide", "extract", "-sf", stego, "-p", pwd, "-xf", outfile, "-f"]
    run_cmd(cmd)

def main():
    while True:
        print("\n=== Crypto + Stego Tool ===")
        print("1. Enkripsi file pakai OpenSSL AES-256")
        print("2. Dekripsi file OpenSSL AES-256")
        print("3. Steghide embed")
        print("4. Steghide extract")
        print("5. Keluar")
        choice = input("Pilih [1-5]: ").strip()

        if choice == "1": openssl_encrypt()
        elif choice == "2": openssl_decrypt()
        elif choice == "3": steghide_embed()
        elif choice == "4": steghide_extract()
        elif choice == "5": sys.exit(0)
        else: print("[!] Pilihan salah")

if __name__ == "__main__":
    main()
