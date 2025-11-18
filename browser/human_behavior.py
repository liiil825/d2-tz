import asyncio
import random
import logging

class HumanBehaviorSimulator:
    """人类行为模拟器"""
    
    def __init__(self, page):
        self.page = page
    
    async def simulate_scrolling(self):
        """模拟滚动行为"""
        try:
            for _ in range(3):
                await self.page.evaluate("window.scrollBy(0, arguments[0])", random.randint(100, 300))
                await asyncio.sleep(random.uniform(0.5, 2.0))
        except Exception as e:
            logging.warning(f"模拟滚动行为时出错: {str(e)}")
    
    async def simulate_mouse_movement(self):
        """模拟鼠标移动"""
        try:
            await self.page.mouse.move(
                random.randint(100, 800),
                random.randint(100, 600),
                steps=random.randint(5, 20)
            )
            await asyncio.sleep(random.uniform(0.3, 1.0))
        except Exception as e:
            logging.warning(f"模拟鼠标移动时出错: {str(e)}")
    
    async def simulate_enhanced_behavior(self):
        """模拟增强版人类行为"""
        try:
            logging.info("执行增强版人类行为模拟...")
            # 随机滚动模式
            scroll_positions = [random.randint(100, 300) for _ in range(5)]
            for pos in scroll_positions:
                await self.page.evaluate(f"window.scrollBy(0, {pos})")
                await asyncio.sleep(random.uniform(0.5, 1.5))
            
            # 回到页面顶部
            await self.page.evaluate("window.scrollTo(0, 0)")
            await asyncio.sleep(random.uniform(1, 2))
            
            # 额外的随机延迟
            await asyncio.sleep(random.uniform(2, 3))
            logging.info("增强版人类行为模拟完成")
        except Exception as e:
            logging.warning(f"模拟增强人类行为时出错，但继续执行: {str(e)}")
    
    async def simulate_all_behavior(self):
        """模拟所有人类行为"""
        await self.simulate_scrolling()
        await self.simulate_mouse_movement()
        logging.info("模拟人类行为完成")