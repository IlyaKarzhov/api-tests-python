import allure

from managers.advertisements_manager import AdvertisementsManager
from models.advertisements import AdvertisementCreateResponse


@allure.feature("My Advertisements")
@allure.story("List")
class TestMyAdvertisements:

    @allure.title("My advertisements contain the created ad")
    @allure.severity(allure.severity_level.CRITICAL)
    @allure.description("После создания объявление должно появиться в списке /my/advertisements.")
    def test_my_advertisements_contains_created(
        self,
        adv_manager: AdvertisementsManager,
        created_advertisement: AdvertisementCreateResponse,
    ):
        result = adv_manager.get_my_advertisements()
        ids = [item.id for item in result.items]
        assert created_advertisement.id in ids

    @allure.title("Deleted ad disappears from my advertisements")
    @allure.severity(allure.severity_level.NORMAL)
    @allure.description("После удаления объявление не должно отображаться в /my/advertisements.")
    def test_deleted_ad_not_in_my_list(self, adv_manager: AdvertisementsManager):
        adv = adv_manager.create_advertisement()
        adv_manager.delete_advertisement(adv.id)

        result = adv_manager.get_my_advertisements()
        ids = [item.id for item in result.items]
        assert adv.id not in ids
