from cleaner import clean_all_sectors
from data_analyzer import process_data_sectors
from data_service import create_sector_view, load_data
from problem_analyzer import analyze_problems
from all_sectors_analizer import analyze_all_sectors


def main() -> None:
    data = load_data()
    all_sectors = create_sector_view(data)

    print("Размер матрицы:", data.shape)
    print("Количество датчиков:", data.size)
    print("Количество секторов:", all_sectors.shape[0] * all_sectors.shape[1])

    analyze_problems(all_sectors)
    clean_all_sectors(all_sectors)
    process_data_sectors(all_sectors)
    analyze_all_sectors()

    print("Анализ завершён.")
    print("Результаты сохранены в папке results.")


if __name__ == "__main__":
    main()
