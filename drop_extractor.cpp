#include "Drop.hpp"
#include "DropFinder.hpp"
#include "LVM.hpp"
#include "constants.hpp"
#include "file.hpp"
#include "normalizer.hpp"
#include "utils.hpp"
#include "cli.hpp"

unsigned long long total_size = 0;


void processLine(LVM &lvm, std::string line, size_t &gotas,
                 std::ofstream &outFile)
{
    DropFinder dropFinder;
    lvm.addSensorData(line); // Agrega datos al buffer
    total_size++;
    uint bad_line = 6273227;

    if (lvm.size() == DROP_SIZE * 2)
    {
        if (lvm.totalUsed != 0)
        {
            return;
        }

        Drop drop;
        do
        {
            drop = dropFinder.findDrop(lvm, total_size==bad_line);
            if (!drop.valid)
            {
                break;
            }
            // Marcar la data de la gota como usada
            lvm.setUsed(drop.u1, drop.u1 + drop.size() - 1);

            std::cout << drop.u1 + total_size - 2 * DROP_SIZE + 1 << std::endl;

            // Darle un ID a la gota
            drop.id = ++gotas;

            // Write the drop data to a file
            drop.writeToFile(outFile);

            // Print drop debugging info
            // drop.debug();
        } while (true);

        if(total_size == bad_line) {
            // for(auto row : lvm) {
            //     std::cout << std::fixed << std::setprecision(10) << row.time << " " << row.sensor1 << " " << row.sensor2 << std::endl;
            // }
            exit(0);
        }

        lvm.setUsed(0, DROP_SIZE - 1);
    }
}

void perform(const std::string &filePath, const std::string &outPath)
{
    auto file = openFileRead(filePath);
    auto outFile = openFileWrite(outPath);

    CLI cli;
    size_t totalLines = utils::countLines(filePath);
    // cli.startProgress("process", "Processing data", totalLines);

    LVM lvm(2 * DROP_SIZE);
    size_t gotas = 0;
    std::string line;
    size_t currentLine = 0;

    while (std::getline(file, line))
    {
        processLine(lvm, line, gotas, outFile);
        // cli.updateProgress("process", ++currentLine);
    }

    // cli.finishProgress("process");
    // cli.printSuccess("Processing complete found " + std::to_string(gotas) + " drops!");
}

int main(int argc, char *argv[])
{
    

    std::filesystem::path outPath = std::filesystem::current_path() / "drops.dat";

    try
    {
        perform(argv[1], outPath);
    }
    catch (const std::exception &e)
    {
        std::cerr << "Error: " << e.what() << std::endl;
        return 1;
    }

    return 0;
}
