def aggregate_signals(signals):

    aggregated = {
        "media_mentions": signals["media_mentions"],
        "expansion_signals": signals["expansion_signals"],
        "product_launches": signals["product_launches"]
    }

    return aggregated