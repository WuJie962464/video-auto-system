import requests
from bs4 import BeautifulSoup
import re
import json
from typing import List, Dict, Any

class Crawler:
    def __init__(self):
        self.headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
        }
    
    def crawl_bt_site(self, url: str, rules: Dict[str, Any]) -> List[Dict[str, Any]]:
        """爬取BT资源站点"""
        try:
            response = requests.get(url, headers=self.headers, timeout=30)
            response.raise_for_status()
            soup = BeautifulSoup(response.text, 'html.parser')
            
            resources = []
            
            # 根据规则提取资源
            if 'list_selector' in rules:
                items = soup.select(rules['list_selector'])
                for item in items:
                    resource = {}
                    
                    # 提取标题
                    if 'title_selector' in rules:
                        title_elem = item.select_one(rules['title_selector'])
                        if title_elem:
                            resource['title'] = title_elem.text.strip()
                    
                    # 提取链接
                    if 'link_selector' in rules:
                        link_elem = item.select_one(rules['link_selector'])
                        if link_elem and link_elem.get('href'):
                            resource['url'] = link_elem.get('href')
                            if not resource['url'].startswith('http'):
                                resource['url'] = url + resource['url']
                    
                    # 提取磁力链接
                    if 'magnet_selector' in rules:
                        magnet_elem = item.select_one(rules['magnet_selector'])
                        if magnet_elem and magnet_elem.get('href'):
                            resource['magnet'] = magnet_elem.get('href')
                    
                    if 'title' in resource and ('url' in resource or 'magnet' in resource):
                        resources.append(resource)
            
            return resources
        except Exception as e:
            print(f"爬取BT站点失败: {e}")
            return []
    
    def crawl_magnet_site(self, url: str, rules: Dict[str, Any]) -> List[Dict[str, Any]]:
        """爬取磁力链接站点"""
        # 与BT站点爬取类似，可能需要针对磁力链接站点的特殊处理
        return self.crawl_bt_site(url, rules)
    
    def crawl_http_site(self, url: str, rules: Dict[str, Any]) -> List[Dict[str, Any]]:
        """爬取HTTP直接下载站点"""
        try:
            response = requests.get(url, headers=self.headers, timeout=30)
            response.raise_for_status()
            soup = BeautifulSoup(response.text, 'html.parser')
            
            resources = []
            
            if 'list_selector' in rules:
                items = soup.select(rules['list_selector'])
                for item in items:
                    resource = {}
                    
                    if 'title_selector' in rules:
                        title_elem = item.select_one(rules['title_selector'])
                        if title_elem:
                            resource['title'] = title_elem.text.strip()
                    
                    if 'link_selector' in rules:
                        link_elem = item.select_one(rules['link_selector'])
                        if link_elem and link_elem.get('href'):
                            resource['url'] = link_elem.get('href')
                            if not resource['url'].startswith('http'):
                                resource['url'] = url + resource['url']
                    
                    if 'title' in resource and 'url' in resource:
                        resources.append(resource)
            
            return resources
        except Exception as e:
            print(f"爬取HTTP站点失败: {e}")
            return []
    
    def crawl_netdisk_site(self, url: str, rules: Dict[str, Any]) -> List[Dict[str, Any]]:
        """爬取网盘资源站点"""
        try:
            response = requests.get(url, headers=self.headers, timeout=30)
            response.raise_for_status()
            soup = BeautifulSoup(response.text, 'html.parser')
            
            resources = []
            
            if 'list_selector' in rules:
                items = soup.select(rules['list_selector'])
                for item in items:
                    resource = {}
                    
                    if 'title_selector' in rules:
                        title_elem = item.select_one(rules['title_selector'])
                        if title_elem:
                            resource['title'] = title_elem.text.strip()
                    
                    if 'link_selector' in rules:
                        link_elem = item.select_one(rules['link_selector'])
                        if link_elem and link_elem.get('href'):
                            resource['url'] = link_elem.get('href')
                            if not resource['url'].startswith('http'):
                                resource['url'] = url + resource['url']
                    
                    if 'password_selector' in rules:
                        password_elem = item.select_one(rules['password_selector'])
                        if password_elem:
                            resource['password'] = password_elem.text.strip()
                    
                    if 'title' in resource and 'url' in resource:
                        resources.append(resource)
            
            return resources
        except Exception as e:
            print(f"爬取网盘站点失败: {e}")
            return []
    
    def crawl(self, site_type: str, url: str, rules: Dict[str, Any]) -> List[Dict[str, Any]]:
        """根据站点类型选择爬取方法"""
        if site_type == 'bt':
            return self.crawl_bt_site(url, rules)
        elif site_type == 'magnet':
            return self.crawl_magnet_site(url, rules)
        elif site_type == 'http':
            return self.crawl_http_site(url, rules)
        elif site_type == 'netdisk':
            return self.crawl_netdisk_site(url, rules)
        else:
            print(f"不支持的站点类型: {site_type}")
            return []
