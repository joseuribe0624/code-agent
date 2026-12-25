import os

class FilePath:

    def __init__(self, working_dir, directory):
        self.working_dir = working_dir
        self.directory = directory
        #we get the absolute path of the working dir
        self.__working_dir_abs = os.path.abspath(self.working_dir)
        self.__target_dir = os.path.normpath(os.path.join(self.__working_dir_abs, self.directory))
        

    def get_abs_working_dir(self) -> str:
        return self.__working_dir_abs

    def get_target_dir(self) -> str:
        return self.__target_dir

    def is_permitted_dir(self) -> bool:
        #we need to validate that the directory is within the working dir
        #finds the longest sub-path shared by two paths.
        if os.path.commonpath([self.__working_dir_abs, self.__target_dir]) != self.__working_dir_abs:
            return False
        return True

    def is_directory(self) -> bool:
        if not os.path.isdir(self.__target_dir):
            return False
        return True

    def is_file(self) -> bool:
        if not os.path.isfile(self.__target_dir):
            return False
        return True