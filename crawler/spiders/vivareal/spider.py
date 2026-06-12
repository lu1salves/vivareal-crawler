import random
from math import ceil
import scrapy
from urllib.parse import urlencode
from crawler.items import ImovelItem
from crawler.spiders.vivareal.config import (
    BASE_URL, PAGE_SIZE, HEADERS, PARAMS, INCLUDE_FIELDS,
    CUSTOM_SETTINGS, PROXY,
    PAGINATION_LIMIT, PRICE_RANGE_MIN, PRICE_RANGE_MAX, COUNT_ONLY_FIELDS,
)


def _fmt(price):
    if price >= 1_000_000:
        return f"R${price / 1_000_000:.1f}M"
    if price >= 1_000:
        return f"R${price / 1_000:.0f}k"
    return f"R${price}"


class VivarealSpider(scrapy.Spider):
    name = "vivareal"
    custom_settings = CUSTOM_SETTINGS

    async def start(self):
        yield self._make_count_request(PRICE_RANGE_MIN, PRICE_RANGE_MAX)

    # --- request factories ---------------------------------------------------

    def _make_count_request(self, price_min, price_max):
        params = {
            **PARAMS,
            "priceMin": price_min,
            "priceMax": price_max,
            "page": 1,
            "size": 28,
            "from": 0,
            "includeFields": INCLUDE_FIELDS,
        }
        url = f"{BASE_URL}?{urlencode(params)}"
        return scrapy.Request(
            url=url,
            headers=HEADERS,
            callback=self.parse_count,
            meta={"proxy": PROXY, "price_min": price_min, "price_max": price_max},
        )

    def _make_listing_request(self, offset, price_min, price_max):
        page = (offset // PAGE_SIZE) + 1
        params = {
            **PARAMS,
            "priceMin": price_min,
            "priceMax": price_max,
            "page": page,
            "size": PAGE_SIZE,
            "from": offset,
            "includeFields": INCLUDE_FIELDS,
        }
        url = f"{BASE_URL}?{urlencode(params)}"
        return scrapy.Request(
            url=url,
            headers=HEADERS,
            callback=self.parse,
            meta={
                "proxy": PROXY,
                "price_min": price_min,
                "price_max": price_max,
                "page": page,
            },
        )

    # --- callbacks -----------------------------------------------------------

    def parse_count(self, response):
        data = response.json()
        total_count = data.get("search", {}).get("totalCount", 0)
        price_min = response.meta["price_min"]
        price_max = response.meta["price_max"]
        label = f"[{_fmt(price_min)}–{_fmt(price_max)}]"

        if total_count == 0:
            self.logger.info(f"{label} 0 itens → pulando")
            return

        if total_count <= PAGINATION_LIMIT or price_min == price_max:
            total_pages = ceil(total_count / PAGE_SIZE)
            self.logger.info(
                f"{label} {total_count} itens → {total_pages} páginas"
            )
            offsets = [p * PAGE_SIZE for p in range(total_pages)]
            random.shuffle(offsets)
            for offset in offsets:
                yield self._make_listing_request(offset, price_min, price_max)
        else:
            mid = (price_min + price_max) // 2
            self.logger.info(
                f"{label} {total_count} itens → dividindo em"
                f" {_fmt(price_min)}–{_fmt(mid)} e {_fmt(mid + 1)}–{_fmt(price_max)}"
            )
            yield self._make_count_request(price_min, mid)
            yield self._make_count_request(mid + 1, price_max)

    def parse(self, response):
        data = response.json()
        result = data.get("search", {}).get("result", {})
        listings = result.get("listings", [])
        self.logger.info(
            f"[{_fmt(response.meta['price_min'])}–{_fmt(response.meta['price_max'])}]"
            f" página {response.meta['page']} → {len(listings)} itens"
        )
        for entry in listings:
            yield self._parse_listing(entry)

    # --- item extraction -----------------------------------------------------

    def _parse_listing(self, entry):
        listing = entry.get("listing", {})
        account = entry.get("account", {})
        medias = entry.get("medias", [])
        link = entry.get("link", {})

        pricing = listing.get("pricingInfos", [])
        sale = next((p for p in pricing if p.get("businessType") == "SALE"), {})

        address = listing.get("address", {})
        point = address.get("point", {})

        item = ImovelItem()
        item["id"] = listing.get("id")
        item["title"] = listing.get("title")
        item["description"] = listing.get("description")
        item["property_type"] = listing.get("propertyType")
        item["listing_type"] = listing.get("listingType")
        item["bedrooms"] = listing.get("bedrooms", [])
        item["bathrooms"] = listing.get("bathrooms", [])
        item["parking_spaces"] = listing.get("parkingSpaces", [])
        item["suites"] = listing.get("suites", [])
        item["usable_areas"] = listing.get("usableAreas", [])
        item["total_areas"] = listing.get("totalAreas", [])
        item["floors"] = listing.get("floors", [])
        item["unit_floor"] = listing.get("unitFloor")
        item["amenities"] = listing.get("amenities", [])
        item["price"] = sale.get("price")
        item["condo_fee"] = sale.get("monthlyCondoFee")
        item["iptu"] = sale.get("yearlyIptu")
        item["condominium_name"] = listing.get("condominiumName")
        item["address_street"] = address.get("street")
        item["address_number"] = address.get("streetNumber")
        item["address_neighborhood"] = address.get("neighborhood")
        item["address_city"] = address.get("city")
        item["address_state"] = address.get("state")
        item["address_zip"] = address.get("zipCode")
        item["lat"] = point.get("lat")
        item["lon"] = point.get("lon")
        item["advertiser_name"] = account.get("name")
        item["whatsapp"] = listing.get("whatsappNumber")
        item["url"] = "https://www.vivareal.com.br" + link.get("href", "")
        item["images"] = [m.get("url") for m in medias if m.get("type") == "IMAGE"]
        item["created_at"] = listing.get("createdAt")
        item["updated_at"] = listing.get("updatedAt")
        return item
