import cv2
import numpy as np


# Create a sky-blue canvas
house = np.ones((500, 700, 3), dtype=np.uint8)
house[:] = (235, 180, 100)

# Draw the ground
cv2.rectangle(house, (0, 360), (700, 500), (80, 170, 60), -1)

# Draw the rectangular house
cv2.rectangle(house, (180, 180), (520, 360), (220, 220, 220), -1)
cv2.rectangle(house, (180, 180), (520, 360), (60, 60, 60), 4)

# Draw the triangular roof
roof_points = np.array([[180, 180], [350, 70], [520, 180]])
cv2.fillPoly(house, [roof_points], (60, 80, 180))
cv2.polylines(house, [roof_points], True, (40, 40, 40), 4)

# Draw the door and a window
cv2.rectangle(house, (315, 250), (385, 360), (120, 180, 230), -1)
cv2.rectangle(house, (315, 250), (385, 360), (60, 60, 60), 4)
cv2.rectangle(house, (215, 225), (285, 295), (230, 245, 180), -1)
cv2.rectangle(house, (215, 225), (285, 295), (60, 60, 60), 4)
cv2.line(house, (250, 225), (250, 295), (60, 60, 60), 3)
cv2.line(house, (215, 260), (285, 260), (60, 60, 60), 3)

# Show and save the drawing
cv2.imwrite("opencv/house.png", house)
cv2.imshow("House", house)
cv2.waitKey(1000)
cv2.destroyAllWindows()
