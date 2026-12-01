class Solution:
    def trap(self, height: List[int]) -> int:
        rMax = []
        lMax = -float('inf')
        volume = 0
        for i in range(len(height) - 1, -1, -1):
            if rMax:
                rMax.append(max(height[i], rMax[-1]))
            else:
                rMax.append(height[i])
        rMax.reverse()
        for i in range(len(height)):
            lMax = max(height[i], lMax)
            lrMax = min(lMax, rMax[i])
            volume += max(0, lrMax - height[i])
        return volume