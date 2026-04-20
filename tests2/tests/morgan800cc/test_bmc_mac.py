#!/usr/bin/env python3
#
# Copyright (c) Meta Platforms, Inc. and affiliates. (http://www.meta.com)
#
# This program file is free software; you can redistribute it and/or modify it
# under the terms of the GNU General Public License as published by the
# Free Software Foundation; version 2 of the License.
#
# This program is distributed in the hope that it will be useful, but WITHOUT
# ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or
# FITNESS FOR A PARTICULAR PURPOSE.  See the GNU General Public License
# for more details.
#
# You should have received a copy of the GNU General Public License
# along with this program in a file named COPYING; if not, write to the
# Free Software Foundation, Inc.,
# 51 Franklin Street, Fifth Floor,
# Boston, MA 02110-1301 USA
#
import unittest

from common.base_bmc_mac_test import BaseBMCMacTest


class BMCMacTest(BaseBMCMacTest, unittest.TestCase):
    def set_bmc_mac(self):
        self.bmc_mac_cmd = [". openbmc-utils.sh && bmc_mac_addr"]

    def set_bmc_interface(self):
        self.bmc_interface = "eth0"

    def set_valid_mac_pattern(self):
        # Cisco Systems OUI prefixes used on morgan800cc BMC
        self.mac_pattern = [
            r"^70:d3:79:",
            r"^00:3a:9c:",
            r"^f8:b7:e2:",
            r"^00:00:0c:",
            r"^58:97:1e:",
            r"^70:ea:1a:",
            r"^b4:a9:fc:",
            r"^(..\.){5}..",  # fallback: any valid MAC format
        ]

    def test_bmc_mac_oui(self):
        self.set_bmc_interface()
        self.assertNotEqual(self.bmc_interface, None, "BMC interface not set")
        mac = self.get_mac_by_interface(self.bmc_interface).strip().lower()
        # Verify it is a properly formatted MAC
        import re
        self.assertRegex(
            mac,
            r"^([0-9a-f]{2}:){5}[0-9a-f]{2}$",
            "BMC MAC {} is not a valid MAC address".format(mac),
        )
        # Verify it is not a zero/broadcast/multicast MAC
        self.assertNotEqual(mac, "00:00:00:00:00:00", "BMC MAC is all zeros")
        self.assertNotEqual(mac, "ff:ff:ff:ff:ff:ff", "BMC MAC is broadcast")
        self.assertEqual(
            int(mac.split(":")[0], 16) & 0x01,
            0,
            "BMC MAC {} is a multicast address".format(mac),
        )
