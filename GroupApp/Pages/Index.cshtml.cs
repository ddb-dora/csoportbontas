using Microsoft.AspNetCore.Mvc;
using Microsoft.AspNetCore.Mvc.RazorPages;

using Microsoft.AspNetCore.Mvc.RazorPages;
using GroupApp.Models;
using GroupApp.Services;

namespace GroupApp.Pages;

public class IndexModel : PageModel
{
    private readonly GroupService _groupService;

    public IndexModel(GroupService groupService)
    {
        _groupService = groupService;
    }

    public List<Member> Members { get; set; } = new();
    public List<List<Member>>? Groups { get; set; }

    public void OnGet()
    {
        Members = new List<Member>
        {
            new Member { Id = 1, Name = "Anna", Sex = "f", Age = 25 },
            new Member { Id = 2, Name = "Bela", Sex = "m", Age = 30 },
            new Member { Id = 3, Name = "Cecil", Sex = "f", Age = 28 },
            new Member { Id = 4, Name = "David", Sex = "m", Age = 32 }
        };
    }

    public void OnPostGenerate()
    {
        OnGet(); // reload members

        Groups = _groupService.CreateGroups(Members);
    }
}