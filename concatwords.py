#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdbool.h>

#define HASH_SIZE 2047 

typedef struct HashNode {
    char* word;
    int expected_count;
    int current_count;
    int last_seen_id; 
    struct HashNode* next;
} HashNode;
unsigned int get_hash(const char* str, int len) {
    unsigned int hash = 5381;
    for (int i = 0; i < len; i++) {
        hash = ((hash << 5) + hash) + str[i];
    }
    return hash % HASH_SIZE;
}
int* findSubstring(char* s, char** words, int wordsSize, int* returnSize) {
    *returnSize = 0;
    if (!s || !words || wordsSize == 0) return NULL;

    int s_len = strlen(s);
    int word_len = strlen(words[0]);
    int total_len = word_len * wordsSize;

    if (s_len < total_len) return NULL;
    int* result = (int*)malloc(sizeof(int) * (s_len - total_len + 1));
    if (!result) return NULL;
    HashNode** hash_table = (HashNode**)calloc(HASH_SIZE, sizeof(HashNode*));

    HashNode* node_pool = (HashNode*)malloc(sizeof(HashNode) * wordsSize);
    int pool_idx = 0;
    for (int i = 0; i < wordsSize; i++) {
        unsigned int h = get_hash(words[i], word_len);
        HashNode* curr = hash_table[h];
        while (curr) {
            if (strcmp(curr->word, words[i]) == 0) {
                curr->expected_count++;
                break;
            }
            curr = curr->next;
        }
        if (!curr) {
            HashNode* new_node = &node_pool[pool_idx++];
            new_node->word = words[i];
            new_node->expected_count = 1;
            new_node->current_count = 0;
            new_node->last_seen_id = -1;
            new_node->next = hash_table[h];
            hash_table[h] = new_node;
        }
    }

    int run_id = 0; 
    for (int i = 0; i < word_len; i++) {
        int left = i;
        int right = i;
        int matched_words_count = 0;
        run_id++; 

        while (right + word_len <= s_len) {

            char* right_word_ptr = s + right;
            unsigned int h = get_hash(right_word_ptr, word_len);
            HashNode* target_node = hash_table[h];

            while (target_node) {
                if (strncmp(target_node->word, right_word_ptr, word_len) == 0) {
                    break;
                }
                target_node = target_node->next;
            }

            right += word_len;

            if (target_node) {
            
                if (target_node->last_seen_id != run_id) {
                    target_node->current_count = 0;
                    target_node->last_seen_id = run_id;
                }

                target_node->current_count++;
                matched_words_count++;

                while (target_node->current_count > target_node->expected_count) {
                    char* left_word_ptr = s + left;
                    unsigned int lh = get_hash(left_word_ptr, word_len);
                    HashNode* left_node = hash_table[lh];

                    while (left_node) {
                        if (strncmp(left_node->word, left_word_ptr, word_len) == 0) {
                            break;
                        }
                        left_node = left_node->next;
                    }

                    if (left_node && left_node->last_seen_id == run_id) {
                        left_node->current_count--;
                    }
                    matched_words_count--;
                    left += word_len;
                }
                if (matched_words_count == wordsSize) {
                    result[(*returnSize)++] = left;
                }
            } else {
    
                matched_words_count = 0;
                left = right;
                run_id++; 
            }
        }
    }
    
    free(node_pool);
    free(hash_table);

    return result;
}
