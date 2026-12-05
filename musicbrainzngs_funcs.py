"""مولّد تلقائياً — مكتبة musicbrainzngs لـ APL.

مكتبة musicbrainzngs للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية musicbrainzngs، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MUSICBRAINZNGS_FUNCS = {
    "موسيكبرينزنجس_كا_جلب_ريليس_جمّع_يماج_فرونت": "musicbrainzngs.caa.get_release_group_image_front",
    "موسيكبرينزنجس_كا_جلب_ريليس_جمّع_يماج_قائمة": "musicbrainzngs.caa.get_release_group_image_list",
    "موسيكبرينزنجس_كا_جلب_يماج": "musicbrainzngs.caa.get_image",
    "موسيكبرينزنجس_كا_جلب_يماج_باك": "musicbrainzngs.caa.get_image_back",
    "موسيكبرينزنجس_كا_جلب_يماج_فرونت": "musicbrainzngs.caa.get_image_front",
    "موسيكبرينزنجس_كا_جلب_يماج_قائمة": "musicbrainzngs.caa.get_image_list",
    "موسيكبرينزنجس_كا_ضبط_كا_هوستنام": "musicbrainzngs.caa.set_caa_hostname",
    "موسيكبرينزنجس_مبكسمل_بارس_اتريبوتيس": "musicbrainzngs.mbxml.parse_attributes",
    "موسيكبرينزنجس_مبكسمل_بارس_ارتيست": "musicbrainzngs.mbxml.parse_artist",
    "موسيكبرينزنجس_مبكسمل_بارس_ارتيست_قائمة": "musicbrainzngs.mbxml.parse_artist_list",
    "موسيكبرينزنجس_مبكسمل_بارس_ارتيست_كريديت": "musicbrainzngs.mbxml.parse_artist_credit",
    "موسيكبرينزنجس_مبكسمل_بارس_اري": "musicbrainzngs.mbxml.parse_area",
    "موسيكبرينزنجس_مبكسمل_بارس_اري_قائمة": "musicbrainzngs.mbxml.parse_area_list",
    "موسيكبرينزنجس_مبكسمل_بارس_اسم_كريديت": "musicbrainzngs.mbxml.parse_name_credit",
    "موسيكبرينزنجس_مبكسمل_بارس_الياس": "musicbrainzngs.mbxml.parse_alias",
    "موسيكبرينزنجس_مبكسمل_بارس_الياس_قائمة": "musicbrainzngs.mbxml.parse_alias_list",
    "موسيكبرينزنجس_مبكسمل_بارس_انوتاتيون": "musicbrainzngs.mbxml.parse_annotation",
    "موسيكبرينزنجس_مبكسمل_بارس_انوتاتيون_قائمة": "musicbrainzngs.mbxml.parse_annotation_list",
    "موسيكبرينزنجس_مبكسمل_بارس_بلاك": "musicbrainzngs.mbxml.parse_place",
    "موسيكبرينزنجس_مبكسمل_بارس_بلاك_قائمة": "musicbrainzngs.mbxml.parse_place_list",
    "موسيكبرينزنجس_مبكسمل_بارس_تاج": "musicbrainzngs.mbxml.parse_tag",
    "موسيكبرينزنجس_مبكسمل_بارس_تاج_قائمة": "musicbrainzngs.mbxml.parse_tag_list",
    "موسيكبرينزنجس_مبكسمل_بارس_تراك": "musicbrainzngs.mbxml.parse_track",
    "موسيكبرينزنجس_مبكسمل_بارس_تراك_قائمة": "musicbrainzngs.mbxml.parse_track_list",
    "موسيكبرينزنجس_مبكسمل_بارس_ديسك": "musicbrainzngs.mbxml.parse_disc",
    "موسيكبرينزنجس_مبكسمل_بارس_ديسك_قائمة": "musicbrainzngs.mbxml.parse_disc_list",
    "موسيكبرينزنجس_مبكسمل_بارس_راتينج": "musicbrainzngs.mbxml.parse_rating",
    "موسيكبرينزنجس_مبكسمل_بارس_ريسبونس_ميساج": "musicbrainzngs.mbxml.parse_response_message",
    "موسيكبرينزنجس_مبكسمل_بارس_ريكوردينج": "musicbrainzngs.mbxml.parse_recording",
    "موسيكبرينزنجس_مبكسمل_بارس_ريكوردينج_قائمة": "musicbrainzngs.mbxml.parse_recording_list",
    "موسيكبرينزنجس_مبكسمل_بارس_ريلاتيون": "musicbrainzngs.mbxml.parse_relation",
    "موسيكبرينزنجس_مبكسمل_بارس_ريلاتيون_اتريبوت_قائمة": "musicbrainzngs.mbxml.parse_relation_attribute_list",
    "موسيكبرينزنجس_مبكسمل_بارس_ريلاتيون_اتريبوت_يليمينت": "musicbrainzngs.mbxml.parse_relation_attribute_element",
    "موسيكبرينزنجس_مبكسمل_بارس_ريلاتيون_تارجيت": "musicbrainzngs.mbxml.parse_relation_target",
    "موسيكبرينزنجس_مبكسمل_بارس_ريلاتيون_قائمة": "musicbrainzngs.mbxml.parse_relation_list",
    "موسيكبرينزنجس_مبكسمل_بارس_ريليس": "musicbrainzngs.mbxml.parse_release",
    "موسيكبرينزنجس_مبكسمل_بارس_ريليس_جمّع": "musicbrainzngs.mbxml.parse_release_group",
    "موسيكبرينزنجس_مبكسمل_بارس_ريليس_جمّع_قائمة": "musicbrainzngs.mbxml.parse_release_group_list",
    "موسيكبرينزنجس_مبكسمل_بارس_ريليس_قائمة": "musicbrainzngs.mbxml.parse_release_list",
    "موسيكبرينزنجس_مبكسمل_بارس_ريليس_يفينت": "musicbrainzngs.mbxml.parse_release_event",
    "موسيكبرينزنجس_مبكسمل_بارس_ريليس_يفينت_قائمة": "musicbrainzngs.mbxml.parse_release_event_list",
    "موسيكبرينزنجس_مبكسمل_بارس_سيريس": "musicbrainzngs.mbxml.parse_series",
    "موسيكبرينزنجس_مبكسمل_بارس_سيريس_قائمة": "musicbrainzngs.mbxml.parse_series_list",
    "موسيكبرينزنجس_مبكسمل_بارس_كا": "musicbrainzngs.mbxml.parse_caa",
    "موسيكبرينزنجس_مبكسمل_بارس_كدستوب": "musicbrainzngs.mbxml.parse_cdstub",
    "موسيكبرينزنجس_مبكسمل_بارس_كورديناتيس": "musicbrainzngs.mbxml.parse_coordinates",
    "موسيكبرينزنجس_مبكسمل_بارس_كوليكتيون": "musicbrainzngs.mbxml.parse_collection",
    "موسيكبرينزنجس_مبكسمل_بارس_كوليكتيون_قائمة": "musicbrainzngs.mbxml.parse_collection_list",
    "موسيكبرينزنجس_مبكسمل_بارس_لابيل": "musicbrainzngs.mbxml.parse_label",
    "موسيكبرينزنجس_مبكسمل_بارس_لابيل_قائمة": "musicbrainzngs.mbxml.parse_label_list",
    "موسيكبرينزنجس_مبكسمل_بارس_لابيل_معلومات": "musicbrainzngs.mbxml.parse_label_info",
    "موسيكبرينزنجس_مبكسمل_بارس_لابيل_معلومات_قائمة": "musicbrainzngs.mbxml.parse_label_info_list",
    "موسيكبرينزنجس_مبكسمل_بارس_ليفيسبان": "musicbrainzngs.mbxml.parse_lifespan",
    "موسيكبرينزنجس_مبكسمل_بارس_ميديوم": "musicbrainzngs.mbxml.parse_medium",
    "موسيكبرينزنجس_مبكسمل_بارس_ميديوم_قائمة": "musicbrainzngs.mbxml.parse_medium_list",
    "موسيكبرينزنجس_مبكسمل_بارس_ميساج": "musicbrainzngs.mbxml.parse_message",
    "موسيكبرينزنجس_مبكسمل_بارس_نص_ريبريسينتاتيون": "musicbrainzngs.mbxml.parse_text_representation",
    "موسيكبرينزنجس_مبكسمل_بارس_ورك": "musicbrainzngs.mbxml.parse_work",
    "موسيكبرينزنجس_مبكسمل_بارس_ورك_اتريبوت": "musicbrainzngs.mbxml.parse_work_attribute",
    "موسيكبرينزنجس_مبكسمل_بارس_ورك_اتريبوت_قائمة": "musicbrainzngs.mbxml.parse_work_attribute_list",
    "موسيكبرينزنجس_مبكسمل_بارس_ورك_قائمة": "musicbrainzngs.mbxml.parse_work_list",
    "موسيكبرينزنجس_مبكسمل_بارس_ورل": "musicbrainzngs.mbxml.parse_url",
    "موسيكبرينزنجس_مبكسمل_بارس_ورل_قائمة": "musicbrainzngs.mbxml.parse_url_list",
    "موسيكبرينزنجس_مبكسمل_بارس_وفسيت_قائمة": "musicbrainzngs.mbxml.parse_offset_list",
    "موسيكبرينزنجس_مبكسمل_بارس_يسرك": "musicbrainzngs.mbxml.parse_isrc",
    "موسيكبرينزنجس_مبكسمل_بارس_يفينت": "musicbrainzngs.mbxml.parse_event",
    "موسيكبرينزنجس_مبكسمل_بارس_يفينت_قائمة": "musicbrainzngs.mbxml.parse_event_list",
    "موسيكبرينزنجس_مبكسمل_بارس_يكستيرنال_يد_قائمة": "musicbrainzngs.mbxml.parse_external_id_list",
    "موسيكبرينزنجس_مبكسمل_بارس_يليمينت_قائمة": "musicbrainzngs.mbxml.parse_element_list",
    "موسيكبرينزنجس_مبكسمل_بارس_يليمينتس": "musicbrainzngs.mbxml.parse_elements",
    "موسيكبرينزنجس_مبكسمل_بارس_ينسترومينت": "musicbrainzngs.mbxml.parse_instrument",
    "موسيكبرينزنجس_مبكسمل_بارس_ينسترومينت_قائمة": "musicbrainzngs.mbxml.parse_instrument_list",
    "موسيكبرينزنجس_مبكسمل_جلب_خطأ_ميساج": "musicbrainzngs.mbxml.get_error_message",
    "موسيكبرينزنجس_مبكسمل_فيكستاج": "musicbrainzngs.mbxml.fixtag",
    "موسيكبرينزنجس_مبكسمل_ماك_ارتيست_كريديت": "musicbrainzngs.mbxml.make_artist_credit",
    "موسيكبرينزنجس_مبكسمل_ماك_باركود_ريكويست": "musicbrainzngs.mbxml.make_barcode_request",
    "موسيكبرينزنجس_مبكسمل_ماك_تاج_ريكويست": "musicbrainzngs.mbxml.make_tag_request",
    "موسيكبرينزنجس_مبكسمل_ماك_راتينج_ريكويست": "musicbrainzngs.mbxml.make_rating_request",
    "موسيكبرينزنجس_مبكسمل_ماك_يسرك_ريكويست": "musicbrainzngs.mbxml.make_isrc_request",
    "موسيكبرينزنجس_موسيكبرينز_AUTH_IFSET": "musicbrainzngs.musicbrainz.AUTH_IFSET",
    "موسيكبرينزنجس_موسيكبرينز_AUTH_NO": "musicbrainzngs.musicbrainz.AUTH_NO",
    "موسيكبرينزنجس_موسيكبرينز_AUTH_YES": "musicbrainzngs.musicbrainz.AUTH_YES",
    "موسيكبرينزنجس_موسيكبرينز_أضف_ريليسيس_إلى_كوليكتيون": "musicbrainzngs.musicbrainz.add_releases_to_collection",
    "موسيكبرينزنجس_موسيكبرينز_احذف_ريليسيس_فروم_كوليكتيون": "musicbrainzngs.musicbrainz.remove_releases_from_collection",
    "موسيكبرينزنجس_موسيكبرينز_اوث": "musicbrainzngs.musicbrainz.auth",
    "موسيكبرينزنجس_موسيكبرينز_اوثينتيكاتيون_خطأ": "musicbrainzngs.musicbrainz.AuthenticationError",
    "موسيكبرينزنجس_موسيكبرينز_بروس_ارتيستس": "musicbrainzngs.musicbrainz.browse_artists",
    "موسيكبرينزنجس_موسيكبرينز_بروس_بلاسيس": "musicbrainzngs.musicbrainz.browse_places",
    "موسيكبرينزنجس_موسيكبرينز_بروس_ريكوردينجس": "musicbrainzngs.musicbrainz.browse_recordings",
    "موسيكبرينزنجس_موسيكبرينز_بروس_ريليس_جراوبس": "musicbrainzngs.musicbrainz.browse_release_groups",
    "موسيكبرينزنجس_موسيكبرينز_بروس_ريليسيس": "musicbrainzngs.musicbrainz.browse_releases",
    "موسيكبرينزنجس_موسيكبرينز_بروس_لابيلس": "musicbrainzngs.musicbrainz.browse_labels",
    "موسيكبرينزنجس_موسيكبرينز_بروس_وركس": "musicbrainzngs.musicbrainz.browse_works",
    "موسيكبرينزنجس_موسيكبرينز_بروس_ورلس": "musicbrainzngs.musicbrainz.browse_urls",
    "موسيكبرينزنجس_موسيكبرينز_بروس_يفينتس": "musicbrainzngs.musicbrainz.browse_events",
    "موسيكبرينزنجس_موسيكبرينز_جلب_ارتيست_حسب_يد": "musicbrainzngs.musicbrainz.get_artist_by_id",
    "موسيكبرينزنجس_موسيكبرينز_جلب_ارتيستس_ين_كوليكتيون": "musicbrainzngs.musicbrainz.get_artists_in_collection",
    "موسيكبرينزنجس_موسيكبرينز_جلب_اري_حسب_يد": "musicbrainzngs.musicbrainz.get_area_by_id",
    "موسيكبرينزنجس_موسيكبرينز_جلب_بلاسيس_ين_كوليكتيون": "musicbrainzngs.musicbrainz.get_places_in_collection",
    "موسيكبرينزنجس_موسيكبرينز_جلب_بلاك_حسب_يد": "musicbrainzngs.musicbrainz.get_place_by_id",
    "موسيكبرينزنجس_موسيكبرينز_جلب_ريكوردينج_حسب_يد": "musicbrainzngs.musicbrainz.get_recording_by_id",
    "موسيكبرينزنجس_موسيكبرينز_جلب_ريكوردينجس_حسب_يسرك": "musicbrainzngs.musicbrainz.get_recordings_by_isrc",
    "موسيكبرينزنجس_موسيكبرينز_جلب_ريكوردينجس_ين_كوليكتيون": "musicbrainzngs.musicbrainz.get_recordings_in_collection",
    "موسيكبرينزنجس_موسيكبرينز_جلب_ريليس_جمّع_حسب_يد": "musicbrainzngs.musicbrainz.get_release_group_by_id",
    "موسيكبرينزنجس_موسيكبرينز_جلب_ريليس_حسب_يد": "musicbrainzngs.musicbrainz.get_release_by_id",
    "موسيكبرينزنجس_موسيكبرينز_جلب_ريليسيس_حسب_ديسيد": "musicbrainzngs.musicbrainz.get_releases_by_discid",
    "موسيكبرينزنجس_موسيكبرينز_جلب_ريليسيس_ين_كوليكتيون": "musicbrainzngs.musicbrainz.get_releases_in_collection",
    "موسيكبرينزنجس_موسيكبرينز_جلب_سيريس_حسب_يد": "musicbrainzngs.musicbrainz.get_series_by_id",
    "موسيكبرينزنجس_موسيكبرينز_جلب_كوليكتيونس": "musicbrainzngs.musicbrainz.get_collections",
    "موسيكبرينزنجس_موسيكبرينز_جلب_لابيل_حسب_يد": "musicbrainzngs.musicbrainz.get_label_by_id",
    "موسيكبرينزنجس_موسيكبرينز_جلب_ورك_حسب_يد": "musicbrainzngs.musicbrainz.get_work_by_id",
    "موسيكبرينزنجس_موسيكبرينز_جلب_وركس_حسب_يسوك": "musicbrainzngs.musicbrainz.get_works_by_iswc",
    "موسيكبرينزنجس_موسيكبرينز_جلب_وركس_ين_كوليكتيون": "musicbrainzngs.musicbrainz.get_works_in_collection",
    "موسيكبرينزنجس_موسيكبرينز_جلب_ورل_حسب_يد": "musicbrainzngs.musicbrainz.get_url_by_id",
    "موسيكبرينزنجس_موسيكبرينز_جلب_يفينت_حسب_يد": "musicbrainzngs.musicbrainz.get_event_by_id",
    "موسيكبرينزنجس_موسيكبرينز_جلب_يفينتس_ين_كوليكتيون": "musicbrainzngs.musicbrainz.get_events_in_collection",
    "موسيكبرينزنجس_موسيكبرينز_جلب_ينسترومينت_حسب_يد": "musicbrainzngs.musicbrainz.get_instrument_by_id",
    "موسيكبرينزنجس_موسيكبرينز_ريسبونس_خطأ": "musicbrainzngs.musicbrainz.ResponseError",
    "موسيكبرينزنجس_موسيكبرينز_سوبميت_باركوديس": "musicbrainzngs.musicbrainz.submit_barcodes",
    "موسيكبرينزنجس_موسيكبرينز_سوبميت_تاجس": "musicbrainzngs.musicbrainz.submit_tags",
    "موسيكبرينزنجس_موسيكبرينز_سوبميت_راتينجس": "musicbrainzngs.musicbrainz.submit_ratings",
    "موسيكبرينزنجس_موسيكبرينز_سوبميت_يسركس": "musicbrainzngs.musicbrainz.submit_isrcs",
    "موسيكبرينزنجس_موسيكبرينز_سيرتش_ارتيستس": "musicbrainzngs.musicbrainz.search_artists",
    "موسيكبرينزنجس_موسيكبرينز_سيرتش_اريس": "musicbrainzngs.musicbrainz.search_areas",
    "موسيكبرينزنجس_موسيكبرينز_سيرتش_انوتاتيونس": "musicbrainzngs.musicbrainz.search_annotations",
    "موسيكبرينزنجس_موسيكبرينز_سيرتش_بلاسيس": "musicbrainzngs.musicbrainz.search_places",
    "موسيكبرينزنجس_موسيكبرينز_سيرتش_ريكوردينجس": "musicbrainzngs.musicbrainz.search_recordings",
    "موسيكبرينزنجس_موسيكبرينز_سيرتش_ريليس_جراوبس": "musicbrainzngs.musicbrainz.search_release_groups",
    "موسيكبرينزنجس_موسيكبرينز_سيرتش_ريليسيس": "musicbrainzngs.musicbrainz.search_releases",
    "موسيكبرينزنجس_موسيكبرينز_سيرتش_سيريس": "musicbrainzngs.musicbrainz.search_series",
    "موسيكبرينزنجس_موسيكبرينز_سيرتش_لابيلس": "musicbrainzngs.musicbrainz.search_labels",
    "موسيكبرينزنجس_موسيكبرينز_سيرتش_وركس": "musicbrainzngs.musicbrainz.search_works",
    "موسيكبرينزنجس_موسيكبرينز_سيرتش_يفينتس": "musicbrainzngs.musicbrainz.search_events",
    "موسيكبرينزنجس_موسيكبرينز_سيرتش_ينسترومينتس": "musicbrainzngs.musicbrainz.search_instruments",
    "موسيكبرينزنجس_موسيكبرينز_ضبط_بارسير": "musicbrainzngs.musicbrainz.set_parser",
    "موسيكبرينزنجس_موسيكبرينز_ضبط_فورمات": "musicbrainzngs.musicbrainz.set_format",
    "موسيكبرينزنجس_موسيكبرينز_ضبط_معدل_حد": "musicbrainzngs.musicbrainz.set_rate_limit",
    "موسيكبرينزنجس_موسيكبرينز_ضبط_هوستنام": "musicbrainzngs.musicbrainz.set_hostname",
    "موسيكبرينزنجس_موسيكبرينز_ضبط_وسيراجينت": "musicbrainzngs.musicbrainz.set_useragent",
    "موسيكبرينزنجس_موسيكبرينز_مب_بارسير_كسمل": "musicbrainzngs.musicbrainz.mb_parser_xml",
    "موسيكبرينزنجس_موسيكبرينز_مب_بارسير_نول": "musicbrainzngs.musicbrainz.mb_parser_null",
    "موسيكبرينزنجس_موسيكبرينز_موسيك_برينز_خطأ": "musicbrainzngs.musicbrainz.MusicBrainzError",
    "موسيكبرينزنجس_موسيكبرينز_نيتورك_خطأ": "musicbrainzngs.musicbrainz.NetworkError",
    "موسيكبرينزنجس_موسيكبرينز_وساج_خطأ": "musicbrainzngs.musicbrainz.UsageError",
    "موسيكبرينزنجس_موسيكبرينز_ويب_سيرفيك_خطأ": "musicbrainzngs.musicbrainz.WebServiceError",
    "موسيكبرينزنجس_موسيكبرينز_ينفاليد_تضمين_خطأ": "musicbrainzngs.musicbrainz.InvalidIncludeError",
    "موسيكبرينزنجس_موسيكبرينز_ينفاليد_سيرتش_فيلد_خطأ": "musicbrainzngs.musicbrainz.InvalidSearchFieldError",
    "موسيكبرينزنجس_موسيكبرينز_ينفاليد_صفّي_خطأ": "musicbrainzngs.musicbrainz.InvalidFilterError",
    "موسيكبرينزنجس_وتيل_بايتات_إلى_يليمينتري": "musicbrainzngs.util.bytes_to_elementtree",
}

MUSICBRAINZNGS_CONSTS = {
    "موسيكبرينزنجس_لوسين_سبيسيال": "musicbrainzngs.LUCENE_SPECIAL",
    "موسيكبرينزنجس_موسيكبرينز_لوسين_سبيسيال": "musicbrainzngs.musicbrainz.LUCENE_SPECIAL",
}

IMPORT_MODULES = ['musicbrainzngs', 'musicbrainzngs.caa', 'musicbrainzngs.mbxml', 'musicbrainzngs.musicbrainz', 'musicbrainzngs.util']
IMPORT_CHECK = r"(?<![\w.])(?:musicbrainzngs)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MUSICBRAINZNGS_HELP = [
    "# musicbrainzngs - مكتبة musicbrainzngs للغة APL",
]

_MUSICBRAINZNGS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _musicbrainzngs_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MUSICBRAINZNGS_CONSTS:
        return MUSICBRAINZNGS_CONSTS[word]
    if word in MUSICBRAINZNGS_FUNCS:
        return MUSICBRAINZNGS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MUSICBRAINZNGS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MUSICBRAINZNGS_TOKEN.sub(_musicbrainzngs_replace, text)
