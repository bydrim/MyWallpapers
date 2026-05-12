#!/usr/bin/env python

import sys
import os
import requests

# for a unsplash collection, write this script in the console:
# document.querySelectorAll('img[class^="responsiveImg"]').values().toArray().map(x => `${x.src}`.split('?')[0])
urllist = (
  "https://images.unsplash.com/photo-1567335991483-fc7088c63506",
  "https://images.unsplash.com/photo-1697048851717-81d7cbee7ed2",
  "https://images.unsplash.com/photo-1519314885287-6040aee8e4ea",
  "https://images.unsplash.com/photo-1703446592359-fefe8472cc79",
  "https://images.unsplash.com/photo-1660127797386-abad2ee4bc32",
  "https://images.unsplash.com/photo-1588224184423-12456639f381",
  "https://images.unsplash.com/photo-1739705690223-0219a1f06a14",
  "https://images.unsplash.com/photo-1693639953932-ff9d20a7fecd",
  "https://images.unsplash.com/photo-1693856362916-b075ae624176",
  "https://images.unsplash.com/photo-1639506575273-27f22957b54f",
  "https://images.unsplash.com/photo-1576447558637-f884403ea0d4",
  "https://images.unsplash.com/photo-1709146878870-b4246d8e42ba",
  "https://images.unsplash.com/photo-1672357868692-73cf46b52dfd",
  "https://images.unsplash.com/photo-1664954628844-a83af173ce74",
  "https://images.unsplash.com/photo-1723027887196-f1c94c0b2d50",
  "https://images.unsplash.com/photo-1639387130096-7737fc425ec8",
  "https://images.unsplash.com/photo-1464822759023-fed622ff2c3b",
  "https://images.unsplash.com/photo-1485470733090-0aae1788d5af",
  "https://images.unsplash.com/photo-1653634163540-0b95d47da13b",
  "https://images.unsplash.com/photo-1761536257349-2f32381749fc",
  "https://images.unsplash.com/photo-1622171955561-f11f095fc176",
  "https://images.unsplash.com/photo-1637580981046-6e14709be202",
  "https://images.unsplash.com/photo-1602688242000-7c01e596f378",
  "https://images.unsplash.com/photo-1704225982484-b6784500ace9",
  "https://images.unsplash.com/photo-1662622843760-75ebb0d900d4",
  "https://images.unsplash.com/photo-1701959345939-6cc64d0ca93d",
  "https://images.unsplash.com/photo-1702893575487-90a6423e67a6",
  "https://images.unsplash.com/photo-1741986947217-d1a0ecc39149",
  "https://images.unsplash.com/photo-1698446036356-a9913b0b930d",
  "https://images.unsplash.com/photo-1753976528478-835032395597",
  "https://images.unsplash.com/photo-1602680119661-5c90c6a0280d",
  "https://images.unsplash.com/photo-1569700946659-fe1941c71fe4",
  "https://images.unsplash.com/photo-1517410404825-f2a5bc0a7749",
  "https://images.unsplash.com/photo-1663875919989-62c9fa1d2da7",
  "https://images.unsplash.com/photo-1750703080404-75a77ea14d17",
  "https://images.unsplash.com/photo-1746734086500-79d58ab2d8e5",
  "https://images.unsplash.com/photo-1766669082801-bb72709db3a1",
  "https://images.unsplash.com/photo-1496459169807-866e74594fa8",
  "https://images.unsplash.com/photo-1499162526249-f5b8b9ba9923",
  "https://images.unsplash.com/photo-1707755211367-d3eada35e2a5",
  "https://images.unsplash.com/photo-1663676609315-8bf0f7b178d0",
  "https://images.unsplash.com/photo-1526289636136-bce3fd37f962",
  "https://images.unsplash.com/photo-1554176259-aa961fc32671",
  "https://images.unsplash.com/photo-1607543551362-9c1e4f4ac287",
  "https://images.unsplash.com/photo-1579770798329-7f65c79fe766",
  "https://images.unsplash.com/photo-1642371094603-d6f89658c460",
  "https://images.unsplash.com/photo-1621951253953-cb4e5ef24599"
  )
headers = {"User-Agent": "Mozilla/5.0"}

save_dir = os.path.abspath("." if len(sys.argv) < 2 else sys.argv[1])

for url in urllist:
    file_name = f"unsplash-{url.split('/')[-1]}.jpg"
    full_name = f"{save_dir}/{file_name}"
    print(f"Beginning to download {full_name}")

    with requests.get(url, stream=True, headers = headers) as resp:
        resp.raise_for_status()

        with open(full_name, "wb") as file:
            # Read per 10KB
            for chunk in resp.iter_content(10240):
                if not chunk:
                    break

                file.write(chunk)

    print(f"Finished downloading {full_name}")
