#include <bits/stdc++.h>
#define ll long long
using namespace std;

class Game{
    public:
    string game_name;
    string developer;
    unsigned short release_year;
    float rating;
    float price;

    Game(){}

    Game(string game_name_input, string developer_input, unsigned short release_year_input, float rating_input, float price_input){
        game_name = game_name_input;
        developer = developer_input;
        release_year = release_year_input;
        rating = rating_input;
        price = price_input;
    }

    void inputDataUmum(){
        cout << "\n=== INFORMASI GAME ===" << endl;
        cout << "Nama Game: ";
        getline(cin, game_name);
        cout << "Developer: ";
        getline(cin, developer);
        cout << "Tahun Rilis: ";
        cin >> release_year;
        cout << "Rating (0-10): ";
        cin >> rating;
        cout << "Harga: Rp";
        cin >> price;
    }

    void startAnalisis(){
        cout << "\n=== ANALISIS GAME ===" << endl;
    }
};

class RPG: public Game{
    public:
    unsigned int character_count;
    float storyline;
    unsigned int quest_count;

    RPG(){}

    RPG(string game_name_input, string developer_input, unsigned short release_year_input, float rating_input, float price_input, unsigned int character_count_input, float storyline_input, unsigned int quest_count_input)
        : Game(game_name_input, developer_input, release_year_input, rating_input, price_input){

        character_count = character_count_input;
        storyline = storyline_input;
        quest_count = quest_count_input;
    }

    void inputDataRPG(){
        inputDataUmum();

        cout << "Jumlah Karakter: ";
        cin >> character_count;
        cout << "Alur Cerita (0-10): ";
        cin >> storyline;
        cout << "Jumlah Quest: ";
        cin >> quest_count;

        cin.ignore();
    }

    void ujiKelayakan(){
        startAnalisis();

        if(rating >= 7 && storyline >= 7.5 && quest_count >= 25){
            cout << "Status: LAYAK DIMAINKAN" << endl;
            cout << "Alasan: " << endl;
            cout << "- Rating sangat baik (" << rating << "/10)" << endl;
            cout << "- Alur cerita luar biasa (" << storyline << "/10)" << endl;
            cout << "- " << quest_count << " quest tersedia" << endl;
        }else{
            cout << "Status: TIDAK LAYAK DIMAINKAN" << endl;
            cout << "Alasan: " << endl;

            if(rating < 7) cout << "- Rating buruk (" << rating << "/10)" << endl;
            if(storyline < 7.5) cout << "- Alur cerita kurang (" << storyline << "/10)" << endl;
            if(quest_count < 25) cout << "- Quest yang tersedia hanya " << quest_count << " quest" << endl;
        }
    }
};

class FPS: public Game{
    public:
    unsigned int map_count;
    unsigned int weapon_count;
    unsigned int active_player_count;

    FPS(){}

    FPS(string game_name_input, string developer_input, unsigned short release_year_input, float rating_input, float price_input, unsigned int map_count_input, unsigned int weapon_count_input, unsigned int active_player_count_input)
        : Game(game_name_input, developer_input, release_year_input, rating_input, price_input){

        map_count = map_count_input;
        weapon_count = weapon_count_input;
        active_player_count = active_player_count_input;
    }

    void inputDataFPS(){
        inputDataUmum();

        cout << "Jumlah Map: ";
        cin >> map_count;
        cout << "Jumlah Senjata: ";
        cin >> weapon_count;
        cout << "Jumlah Player Aktif: ";
        cin >> active_player_count;

        cin.ignore();
    }

    void ujiKelayakan(){
        startAnalisis();

        if(rating >= 7 && map_count >= 5 && active_player_count >= 1000000){
            cout << "Status: LAYAK DIMAINKAN" << endl;
            cout << "Alasan: " << endl;
            cout << "- Rating sangat baik (" << rating << "/10)" << endl;
            cout << "- Memiliki " << active_player_count << " pemain aktif" << endl;
            cout << "- " << map_count << " map tersedia" << endl;
        }else{
            cout << "Status: TIDAK LAYAK DIMAINKAN" << endl;
            cout << "Alasan: " << endl;

            if(rating < 7) cout << "- Rating buruk (" << rating << "/10)" << endl;
            if(active_player_count < 1000000) cout << "- Memiliki kurang dari 1 juta pemain aktif" << endl;
            if(map_count < 5) cout << "- Map yang tersedia hanya " << map_count << " map" << endl;
        }
    }
};

class Strategy: public Game{
    public:
    float complexity;
    float average_match_duration;
    float difficulty;

    Strategy(){}

    Strategy(string game_name_input, string developer_input, unsigned short release_year_input, float rating_input, float price_input, float complexity_input, float average_match_duration_input, float difficulty_input)
        : Game(game_name_input, developer_input, release_year_input, rating_input, price_input){

        complexity = complexity_input;
        average_match_duration = average_match_duration_input;
        difficulty = difficulty_input;
    }

    void inputDataStrategy(){
        inputDataUmum();

        cout << "Tingkat Kompleksitas (0-10): ";
        cin >> complexity;
        cout << "Rata-rata Lama Match (Menit): ";
        cin >> average_match_duration;
        cout << "Tingkat Kesulitan (0-10): ";
        cin >> difficulty;

        cin.ignore();
    }

    void ujiKelayakan(){
        startAnalisis();

        if(rating >= 7 && (complexity >= 5 || difficulty >= 5)){
            cout << "Status: LAYAK DIMAINKAN" << endl;
            cout << "Alasan: " << endl;
            cout << "- Rating sangat baik (" << rating << "/10)" << endl;
            cout << "- Kompleksitas permainan tinggi (" << complexity << "/10)" << endl;
            cout << "- Tingkat kesulitan game tinggi (" << difficulty << "/10)" << endl;
        }else{
            cout << "Status: TIDAK LAYAK DIMAINKAN" << endl;
            cout << "Alasan: " << endl;

            if(rating < 7) cout << "- Rating buruk (" << rating << "/10)" << endl;
            if(complexity < 5) cout << "- Kompleksitas permainan kurang" << endl;
            if(difficulty < 5) cout << "- Terlalu mudah" << endl;
        }
    }
};

int main(){
    int option;

    cout << "=== JENIS GAME ===" << endl;
    cout << "1. RPG" << endl;
    cout << "2. FPS" << endl;
    cout << "3. Strategy" << endl;
    cout << "Pilih Game (1-3): ";
    cin >> option;
    cin.ignore();

    switch(option){
        case 1:{
            RPG game_rpg;
            game_rpg.inputDataRPG();
            game_rpg.ujiKelayakan();
            break;
        }
        case 2:{
            FPS game_fps;
            game_fps.inputDataFPS();
            game_fps.ujiKelayakan();
            break;
        }
        case 3:{
            Strategy game_strategy;
            game_strategy.inputDataStrategy();
            game_strategy.ujiKelayakan();
            break;
        }
        default:
            cout << "Pilihan tidak valid!!!" << endl;
            break;
    }

    return 0;
}