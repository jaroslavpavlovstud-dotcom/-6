class OpticalDisk:
    def __init__(self, capacity, rpm, laser_nm):
        if capacity <= 0 or rpm <= 0 or laser_nm <= 0:
            raise ValueError("Все параметры диска должны быть положительными")
        self.capacity = capacity
        self.rpm = rpm
        self.laser_nm = laser_nm

    def bytes_in_20_seconds(self):
        tracks = 33_000_000 / self.laser_nm
        bytes_per_track = self.capacity / tracks
        turns = self.rpm * 20 / 60
        return int(bytes_per_track * turns)

    def __gt__(self, other):
        if type(self) is not type(other):
            raise TypeError("Можно сравнивать только диски одного класса")
        return self.capacity > other.capacity


class CD(OpticalDisk):
    def __init__(self, capacity, rpm, laser_nm, audio_minutes):
        super().__init__(capacity, rpm, laser_nm)
        self.audio_minutes = audio_minutes

    def rotation_time(self):
        return 60 / self.rpm


class DVD(OpticalDisk):
    def __init__(self, capacity, rpm, laser_nm, video_minutes):
        super().__init__(capacity, rpm, laser_nm)
        self.video_minutes = video_minutes

    def rotation_time(self):
        return 60 / self.rpm



cd1 = CD(700*1024*1024*8, 300, 1600, 80)
cd2 = CD(650*1024*1024*8, 300, 1600, 74)
dvd1 = DVD(4_700_000_000, 600, 740, 120)
dvd2 = DVD(4_700_000_000, 900, 740, 120)

print("CD, минут аудио:", cd1.audio_minutes)
print("Байт за 20 секунд:", cd1.bytes_in_20_seconds())
print("Время оборота, с:", cd1.rotation_time())

print("DVD, минут видео:", dvd1.video_minutes)
print("Байт за 20 секунд:", dvd1.bytes_in_20_seconds())
print("Время оборота, с:", dvd1.rotation_time())

print("CD1 > CD2:", cd1 > cd2)
print("DVD1 > DVD2:", dvd1 > dvd2)
try:
    print(cd1 > dvd1)
except TypeError as error:
    print("Проверка CD > DVD:", error)
