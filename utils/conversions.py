def convert_pixels_dictance_to_meters(pixel_dictance, reference_height_in_meters, reference_hight_in_pixels):
    return (pixel_dictance * reference_height_in_meters) / reference_hight_in_pixels

def convert_meters_to_pixels_dictance(meters, reference_distance_meters, reference_distance_pixels):
    return (meters / reference_distance_meters) * reference_distance_pixels
