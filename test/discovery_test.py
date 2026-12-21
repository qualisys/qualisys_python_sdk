""" Tests for QTM discovery """

import asyncio

import pytest

from qtm_rt.discovery import Discover, QRTDiscoveryProtocol

# pylint: disable=W0621, C0111, W0212


@pytest.mark.asyncio
async def test_discover_closes_transport_without_errors(mocker):
    """The socket is closed when the search ends, and asyncio reports no error"""
    # Nothing is broadcast, so the search ends on its timeout
    mocker.patch.object(QRTDiscoveryProtocol, "send_discovery_packet")
    errors = []
    asyncio.get_running_loop().set_exception_handler(
        lambda loop, context: errors.append(context)
    )

    discover = Discover("127.0.0.1")
    assert [response async for response in discover] == []
    assert discover._transport is None

    # connection_lost is called on a later iteration of the event loop
    await asyncio.sleep(0.05)
    assert errors == []
