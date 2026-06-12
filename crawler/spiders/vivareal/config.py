import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv(Path(__file__).parents[4] / ".env")

CUSTOM_SETTINGS = {
    "URLLENGTH_LIMIT": 10000,
    "CONCURRENT_REQUESTS_PER_DOMAIN": 2,
    "DOWNLOAD_DELAY": 1,
    "AUTOTHROTTLE_ENABLED": True,
    "AUTOTHROTTLE_TARGET_CONCURRENCY": 1.0,
}

PROXY = os.getenv("PROXY")

BASE_URL = "https://glue-api.vivareal.com/v4/listings"
PAGE_SIZE = 28
PAGINATION_LIMIT = 1000
PRICE_RANGE_MIN = 0
PRICE_RANGE_MAX = 50_000_000
COUNT_ONLY_FIELDS = "search(totalCount)"

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:151.0) Gecko/20100101 Firefox/151.0",
    "Accept": "*/*",
    "Accept-Language": "en-US,en;q=0.9",
    "Referer": "https://www.vivareal.com.br/",
    "x-domain": ".vivareal.com.br",
    "Origin": "https://www.vivareal.com.br",
    "Sec-Fetch-Dest": "empty",
    "Sec-Fetch-Mode": "cors",
    "Sec-Fetch-Site": "cross-site",
}

PARAMS = {
    "categoryPage": "RESULT",
    "business": "SALE",
    "parentId": "null",
    "listingType": "USED",
    "images": "webp",
    #"user": "b346ba18-26b4-4588-a3b2-2b8f30f3d2c1",
    "portal": "VIVAREAL",
    "__zt": "mtc:deduplication2023",
    "addressCity": "Anápolis",
    "addressZone": "",
    "addressStreet": "",
#    "addressLocationId": "BR>Goias>NULL>Goiania>Barrios>Setor Bueno",
    "addressState": "Goiás",
#    "addressNeighborhood": "Setor Bueno",
    #"addressPointLat": "-16.701021",
    #"addressPointLon": "-49.273964",
    "addressType": "neighborhood",
    "__id": "search",
}

INCLUDE_FIELDS = (
    "expansion(search(result(listings(listing(advertiserUrl,h2Tag,expansionType,"
    "contractType,listingsCount,propertyDevelopers,sourceId,displayAddressType,"
    "amenities,usableAreas,constructionStatus,constructionStatusCalendar,listingType,"
    "description,title,stamps,createdAt,deletedAt,floors,unitTypes,nonActivationReason,"
    "providerId,propertyType,unitSubTypes,unitsOnTheFloor,legacyId,id,portal,portals,"
    "unitFloor,parkingSpaces,updatedAt,address,suites,publicationType,externalId,"
    "bathrooms,usageTypes,totalAreas,advertiserId,advertiserContact,whatsappNumber,"
    "bedrooms,acceptExchange,pricingInfos,showPrice,resale,buildings,capacityLimit,"
    "status,priceSuggestion,condominiumName,modality,visitToTheDecoratedCalendar,"
    "enhancedDevelopment),account(config,id,name,logoUrl,licenseNumber,showAddress,"
    "legacyVivarealId,legacyZapId,createdDate,tier,trustScore,totalCountByFilter,"
    "totalCountByAdvertiser),medias,accountLink,link,children(id,usableAreas,totalAreas,"
    "bedrooms,bathrooms,parkingSpaces,pricingInfos))),totalCount)),fullUriFragments,"
    "nearby(search(result(listings(listing(advertiserUrl,h2Tag,expansionType,contractType,"
    "listingsCount,propertyDevelopers,sourceId,displayAddressType,amenities,usableAreas,"
    "constructionStatus,constructionStatusCalendar,listingType,description,title,stamps,"
    "createdAt,deletedAt,floors,unitTypes,nonActivationReason,providerId,propertyType,"
    "unitSubTypes,unitsOnTheFloor,legacyId,id,portal,portals,unitFloor,parkingSpaces,"
    "updatedAt,address,suites,publicationType,externalId,bathrooms,usageTypes,totalAreas,"
    "advertiserId,advertiserContact,whatsappNumber,bedrooms,acceptExchange,pricingInfos,"
    "showPrice,resale,buildings,capacityLimit,status,priceSuggestion,condominiumName,"
    "modality,visitToTheDecoratedCalendar,enhancedDevelopment),account(config,id,name,"
    "logoUrl,licenseNumber,showAddress,legacyVivarealId,legacyZapId,createdDate,tier,"
    "trustScore,totalCountByFilter,totalCountByAdvertiser),medias,accountLink,link,"
    "children(id,usableAreas,totalAreas,bedrooms,bathrooms,parkingSpaces,pricingInfos))),"
    "totalCount)),page,search(result(listings(listing(advertiserUrl,h2Tag,expansionType,"
    "contractType,listingsCount,propertyDevelopers,sourceId,displayAddressType,amenities,"
    "usableAreas,constructionStatus,constructionStatusCalendar,listingType,description,"
    "title,stamps,createdAt,deletedAt,floors,unitTypes,nonActivationReason,providerId,"
    "propertyType,unitSubTypes,unitsOnTheFloor,legacyId,id,portal,portals,unitFloor,"
    "parkingSpaces,updatedAt,address,suites,publicationType,externalId,bathrooms,"
    "usageTypes,totalAreas,advertiserId,advertiserContact,whatsappNumber,bedrooms,"
    "acceptExchange,pricingInfos,showPrice,resale,buildings,capacityLimit,status,"
    "priceSuggestion,condominiumName,modality,visitToTheDecoratedCalendar,"
    "enhancedDevelopment),account(config,id,name,logoUrl,licenseNumber,showAddress,"
    "legacyVivarealId,legacyZapId,createdDate,tier,trustScore,totalCountByFilter,"
    "totalCountByAdvertiser),medias,accountLink,link,children(id,usableAreas,totalAreas,"
    "bedrooms,bathrooms,parkingSpaces,pricingInfos))),totalCount),topoFixo(search(result("
    "listings(listing(advertiserUrl,h2Tag,expansionType,contractType,listingsCount,"
    "propertyDevelopers,sourceId,displayAddressType,amenities,usableAreas,"
    "constructionStatus,constructionStatusCalendar,listingType,description,title,stamps,"
    "createdAt,deletedAt,floors,unitTypes,nonActivationReason,providerId,propertyType,"
    "unitSubTypes,unitsOnTheFloor,legacyId,id,portal,portals,unitFloor,parkingSpaces,"
    "updatedAt,address,suites,publicationType,externalId,bathrooms,usageTypes,totalAreas,"
    "advertiserId,advertiserContact,whatsappNumber,bedrooms,acceptExchange,pricingInfos,"
    "showPrice,resale,buildings,capacityLimit,status,priceSuggestion,condominiumName,"
    "modality,visitToTheDecoratedCalendar,enhancedDevelopment),account(config,id,name,"
    "logoUrl,licenseNumber,showAddress,legacyVivarealId,legacyZapId,createdDate,tier,"
    "trustScore,totalCountByFilter,totalCountByAdvertiser),medias,accountLink,link,"
    "children(id,usableAreas,totalAreas,bedrooms,bathrooms,parkingSpaces,pricingInfos))),"
    "totalCount))"
)
