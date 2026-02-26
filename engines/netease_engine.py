from .base_engine import BaseClickEngine


class NeteaseClickEngine(BaseClickEngine):
    """网易平台点击引擎"""

    def __init__(self, config, logger, user_agent_manager, proxy_manager=None, shared_driver=None, url_template=None):
        super().__init__(config, logger, user_agent_manager, proxy_manager, shared_driver, url_template)
        self.platform_name = "netease"

    def generate_url(self, article_id):
        return f"https://www.163.com/dy/article/{article_id}.html"

    def click(self, article_id):
        try:
            url = self.generate_url(article_id)
            self.logger.info(f"Clicking Netease article: {url}")
            self._setup_browser()
            self.driver.get(url)
            if self._wait_for_page_load():
                self._simulate_user_behavior()
                self.logger.info(f"Successfully clicked Netease article: {article_id}")
                return True
            return False
        except Exception as e:
            self.logger.error(f"Error clicking Netease article {article_id}: {e}")
            return False
