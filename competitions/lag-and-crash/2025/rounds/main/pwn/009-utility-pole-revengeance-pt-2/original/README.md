# Utility Pole: Revengeance (Pt. 2)

ROP LLC.'s new data center is managed by sysadmin Jack, who spends all of his time turning the pages of his books instead of securing the server. As one of our trusted operatives, surely you can root the server and show Jack that he should stop laughing at cat memes during company hours? Login credentials are `jack:jack`, and the flag is in `/dev/sdb`.

Note: This challenge can be solved independently of Utility Pole: Revenge (Pt. 1), but solving part 1 would grant you access to the source code of the kernel module.

## Summary
- **Author:** Kaligula
- **Discord:** kaligula_armblessed
- **Category:** pwn
- **Difficulty:** insane

## Hints

None

## Files

- [`bzImage`](./dist/bzImage)
- [`config`](./dist/config)
- [`flag.txt`](./dist/flag.txt)
- root.img: https://drive.google.com/file/d/15FBu9wM26b76xoySenuBsBocLmUxMuSz/view?usp=sharing
- [`run.sh`](./dist/run.sh)
- [`utilitypole.ko`](./dist/utilitypole.ko)

## Services

- Runs on port `1337`

## Flag

- `LNC25{I_7H1nK_1T5_t1m3_f07_J4Ck_t0_L37_3R_r1P!!}`
