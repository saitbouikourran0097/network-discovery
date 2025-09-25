import re
from typing import Optional
from secure_cartography.enh_int_normalizer import InterfaceNormalizer as EnhancedNormalizer, Platform
#Migrating to enhanced normalizer

class InterfaceNormalizer:
    """A legacy wrapper for the enhanced interface normalizer.

    This class provides a compatibility layer for the new `enh_int_normalizer.py`
    and is intended to be phased out over time.
    """

    @classmethod
    def normalize(cls, interface: str, vendor: Optional[str] = None) -> str:
        """Normalizes an interface name using the enhanced normalizer.

        This method is a wrapper that maintains the old interface, but it is
        recommended to use the enhanced normalizer directly.

        Args:
            interface (str): The interface name to normalize.
            vendor (Optional[str]): The vendor of the device (currently not used).

        Returns:
            str: The normalized interface name.
        """
        # Map old vendor strings to Platform enum if provided
        platform = None
        if vendor:
            vendor_map = {

            }
            platform = vendor_map.get(vendor.lower(), None)

        return EnhancedNormalizer.normalize(interface, platform)

    @classmethod
    def normalize_pair(cls, local_int: str, remote_int: str,
                       local_vendor: Optional[str] = None,
                       remote_vendor: Optional[str] = None) -> tuple[str, str]:
        """Normalizes a pair of local and remote interface names.

        This is a wrapper for the enhanced normalizer and is intended for legacy use.

        Args:
            local_int (str): The local interface name.
            remote_int (str): The remote interface name.
            local_vendor (Optional[str]): The vendor of the local device (not used).
            remote_vendor (Optional[str]): The vendor of the remote device (not used).

        Returns:
            tuple[str, str]: A tuple containing the normalized local and remote
                interface names.
        """
        local = cls.normalize(local_int, local_vendor)
        remote = cls.normalize(remote_int, remote_vendor)
        return local, remote

