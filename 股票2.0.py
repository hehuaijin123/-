import requests
import csv
from bs4 import BeautifulSoup
import time
import re
import os


def scrape_guba_all_pages(stock_code="000003", max_pages=1000):
    """
    爬取股吧多页数据
    stock_code: 股票代码
    max_pages: 最大爬取页数
    """
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
        'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
        'Accept-Language': 'zh-CN,zh;q=0.9,en;q=0.8',
        'Referer': 'https://guba.eastmoney.com/',
    }

    all_data = []
    base_url = "https://guba.eastmoney.com"
    save_path = "E:/"  # 修改保存路径到移动固态硬盘E盘

    try:
        for page in range(1, max_pages + 1):
            print(f"正在爬取股票{stock_code}的第 {page} 页...")

            # 构造URL
            if page == 1:
                url = f"https://guba.eastmoney.com/list,{stock_code}.html"
            else:
                url = f"https://guba.eastmoney.com/list,{stock_code}_{page}.html"

            try:
                resp = requests.get(url, headers=headers, timeout=10)
                resp.encoding = 'utf-8'

                if resp.status_code != 200:
                    print(f"股票{stock_code}第 {page} 页请求失败，状态码: {resp.status_code}")
                    continue

                soup = BeautifulSoup(resp.text, 'html.parser')

                # 查找文章列表
                articles = soup.find_all('tr', class_='listitem')

                if not articles:
                    print(f"股票{stock_code}第 {page} 页未找到文章数据，可能已到最后一页")
                    break

                print(f"股票{stock_code}第 {page} 页找到 {len(articles)} 篇文章")

                # 解析每篇文章
                for i, article in enumerate(articles):
                    try:
                        # 提取阅读数
                        read_elem = article.find('div', class_='read')
                        reading_number = read_elem.text.strip() if read_elem else "0"

                        # 提取评论数
                        reply_elem = article.find('div', class_='reply')
                        comments = reply_elem.text.strip() if reply_elem else "0"

                        # 提取标题和链接
                        title_elem = article.find('div', class_='title')
                        title_link = None
                        post_url = ""
                        title = "无标题"

                        if title_elem:
                            title_link = title_elem.find('a')
                            if title_link:
                                title = title_link.text.strip()
                                # 获取帖子链接（相对路径转绝对路径）
                                href = title_link.get('href', '')
                                if href:
                                    if href.startswith('http'):
                                        post_url = href
                                    else:
                                        post_url = base_url + href

                        # 提取作者 - 根据提供的源代码修正
                        author_elem = article.find('div', class_='author')
                        author = "未知作者"
                        if author_elem:
                            author_link = author_elem.find('a')
                            if author_link:
                                author = author_link.text.strip()

                        # 提取最新日期
                        update_elem = article.find('div', class_='update')
                        latest_date = update_elem.text.strip() if update_elem else "未知日期"

                        # 清理数据
                        title = re.sub(r'\s+', ' ', title)  # 替换多个空格为一个

                        data_row = {
                            '阅读数': reading_number,
                            '评论数': comments,
                            '标题': title,
                            '作者': author,
                            '最新日期': latest_date,
                            '帖子链接': post_url
                        }

                        all_data.append(data_row)

                        # 打印第一条数据作为样本
                        if page == 1 and i == 0:
                            print(f"股票{stock_code}第一条数据样本:")
                            for key, value in data_row.items():
                                print(f"  {key}: {value}")
                            print("-" * 50)

                    except Exception as e:
                        print(f"解析股票{stock_code}第 {page} 页第 {i + 1} 篇文章时出错: {e}")
                        continue

                # 每100页保存一次数据
                if page % 100 == 0 and all_data:
                    batch_filename = f"{save_path}{stock_code}前{max_pages}页数据_批次{page // 100}.csv"
                    try:
                        with open(batch_filename, mode="w", newline='', encoding='utf-8-sig') as f:
                            fieldnames = ['阅读数', '评论数', '标题', '作者', '最新日期', '帖子链接']
                            writer = csv.DictWriter(f, fieldnames=fieldnames)
                            writer.writeheader()
                            writer.writerows(all_data)

                        print(f"已保存股票{stock_code}第 {page // 100} 批次数据到: {batch_filename}")
                        print(f"股票{stock_code}当前已爬取 {len(all_data)} 条数据")

                    except Exception as e:
                        print(f"保存股票{stock_code}批次文件时出错: {e}")

                # 添加延迟，避免请求过快
                time.sleep(1)

            except requests.RequestException as e:
                print(f"股票{stock_code}第 {page} 页网络请求错误: {e}")
                continue

    except Exception as e:
        print(f"股票{stock_code}爬取过程发生错误: {e}")
        return False

    # 保存最终数据到CSV
    if all_data:
        try:
            final_filename = f"{save_path}{stock_code}前{max_pages}页数据.csv"
            with open(final_filename, mode="w", newline='', encoding='utf-8-sig') as f:
                fieldnames = ['阅读数', '评论数', '标题', '作者', '最新日期', '帖子链接']
                writer = csv.DictWriter(f, fieldnames=fieldnames)
                writer.writeheader()
                writer.writerows(all_data)

            print(f"\n股票{stock_code}爬取完成！共获取 {len(all_data)} 条数据")
            print(f"最终数据已保存到: {final_filename}")

            # 显示数据统计
            print("\n数据统计:")
            print(f"总帖子数: {len(all_data)}")
            print(f"有链接的帖子数: {sum(1 for item in all_data if item['帖子链接'])}")

            # 显示前10个不同的作者
            authors = set()
            for item in all_data[:100]:  # 检查前100条数据的作者
                if item['作者'] != "未知作者":
                    authors.add(item['作者'])
                if len(authors) >= 10:
                    break
            print(f"作者分布样本: {authors}")

            return True

        except Exception as e:
            print(f"保存股票{stock_code}最终文件时出错: {e}")
            return False
    else:
        print(f"股票{stock_code}未获取到任何数据")
        return False


def batch_scrape_stocks(stock_codes, max_pages=1000):
    """
    批量爬取多个股票的数据
    stock_codes: 股票代码列表
    max_pages: 每个股票爬取的最大页数
    """
    print(f"开始批量爬取 {len(stock_codes)} 个股票的数据...")
    print(f"股票代码列表: {stock_codes}")

    successful_stocks = []
    failed_stocks = []

    for stock_code in stock_codes:
        print(f"\n{'=' * 50}")
        print(f"开始爬取股票 {stock_code} 的数据...")
        print(f"{'=' * 50}")

        # 爬取当前股票数据
        success = scrape_guba_all_pages(stock_code, max_pages)

        if success:
            successful_stocks.append(stock_code)
        else:
            failed_stocks.append(stock_code)

        # 在股票之间添加较长延迟，避免请求过于频繁
        print(f"\n股票 {stock_code} 爬取完成，等待10秒后开始下一个股票...")
        time.sleep(10)

    # 输出总结报告
    print(f"\n{'=' * 50}")
    print("批量爬取完成！")
    print(f"成功爬取的股票: {successful_stocks}")
    print(f"爬取失败的股票: {failed_stocks}")
    print(f"总计: 成功 {len(successful_stocks)} 个，失败 {len(failed_stocks)} 个")
    print(f"{'=' * 50}")


# 调试函数：查看单个帖子的详细结构
def debug_single_post():
    """
    调试函数：查看单个帖子的HTML结构
    """
    test_html = '''
    <tr class="listitem"><td><div class="read">247</div></td><td><div class="reply">4</div></td><td><div class="title"><a data-postid="1625450915" data-posttype="0" href="/news,000006,1625450915.html">摘自24年报，3、公司紧跟国家发展新质生产力的要求，加大改革创新力度，深入开展转</a></div></td><td><div class="author"><<a href="//i.eastmoney.com/5382013400676476">东方投资工作室</a></div></td><td><div class="update">11-15 04:08</div></td></tr>
    '''

    soup = BeautifulSoup(test_html, 'html.parser')
    article = soup.find('tr', class_='listitem')

    print("测试HTML解析结果:")
    print(f"阅读数: {article.find('div', class_='read').text}")
    print(f"评论数: {article.find('div', class_='reply').text}")
    print(f"标题: {article.find('div', class_='title').find('a').text}")
    print(f"作者: {article.find('div', class_='author').find('a').text}")
    print(f"最新日期: {article.find('div', class_='update').text}")
    print(f"链接: {article.find('div', class_='title').find('a').get('href')}")


# 使用示例
if __name__ == "__main__":
    # 如果需要调试单个帖子解析，取消下面的注释
    # debug_single_post()

    # 定义要爬取的股票代码列表
    stock_codes = ["000004", "000005", "000007", "000008", "000009", "000010"]

    # 批量爬取所有股票
    batch_scrape_stocks(stock_codes, max_pages=1000)

    # 如果你还想爬取其他股票，可以添加到这里
    # additional_stocks = ["000011", "000012", "000013"]
    # batch_scrape_stocks(additional_stocks, max_pages=1000)